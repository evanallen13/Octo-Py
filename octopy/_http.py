"""HTTP transport: one pooled session, retries, rate-limit handling and decoding."""
from __future__ import annotations

import logging
import time
from typing import Any, Callable, Dict, Iterable, Mapping, Optional
from urllib.parse import urlsplit

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from ._version import __version__
from .auth import Auth, NoAuth
from .exceptions import RateLimitError, error_for

log = logging.getLogger("octopy")

#: Default REST API version (the newest GitHub publishes).
DEFAULT_API_VERSION = "2026-03-10"
#: Version GitHub uses when no header is sent; also the safe choice for older GHES.
LEGACY_API_VERSION = "2022-11-28"

_DEFAULT = object()   # "use the client's auth"
_NO_BODY = object()   # "don't send a JSON body"

_TEXT_MEDIA_TYPES = ("application/vnd.github.diff", "application/vnd.github.patch",
                     "application/vnd.github.sha", "application/vnd.github.raw")


class OctoResponse:
    """A decoded API response.

    Attributes:
        data: Parsed JSON (dict/list), ``str`` for text, ``bytes`` for binary
            payloads, or ``None`` for empty responses (e.g. 204 No Content).
        status_code: HTTP status code.
        headers: Response headers (case-insensitive mapping).
        raw: The underlying :class:`requests.Response`.
    """

    __slots__ = ("data", "status_code", "headers", "raw")

    def __init__(self, raw: requests.Response, data: Any):
        self.raw = raw
        self.data = data
        self.status_code = raw.status_code
        self.headers = raw.headers

    @property
    def url(self) -> str:
        return self.raw.url

    @property
    def links(self) -> Dict[str, Dict[str, str]]:
        """Parsed ``Link`` header, e.g. ``links["next"]["url"]``."""
        return self.raw.links

    @property
    def next_url(self) -> Optional[str]:
        return self.raw.links.get("next", {}).get("url")

    def __repr__(self) -> str:
        return f"<OctoResponse {self.status_code} {self.raw.request.method if self.raw.request else ''} {self.url}>"


def decode_body(resp: requests.Response) -> Any:
    """Decode a response body based on its Content-Type."""
    if resp.status_code in (204, 205, 304) or not resp.content:
        return None
    content_type = resp.headers.get("Content-Type", "")
    media = content_type.split(";")[0].strip().lower()
    if media.startswith("application/vnd.github.raw"):
        # Raw file contents: always text, even when the file itself is valid JSON
        return resp.text
    if media == "application/json" or media.endswith("+json"):
        try:
            return resp.json()
        except ValueError:
            return resp.text
    if media.startswith("text/") or "charset=" in content_type.lower() or media in _TEXT_MEDIA_TYPES:
        return resp.text
    return resp.content


def _host_of(url: str) -> str:
    return urlsplit(url).netloc.lower()


def derive_urls(base_url: str) -> Dict[str, str]:
    """Work out the GraphQL and uploads URLs for github.com, GHE.com or GHES."""
    base = base_url.rstrip("/")
    parts = urlsplit(base)
    host = parts.netloc.lower()
    if base.endswith("/api/v3"):  # GitHub Enterprise Server
        root = base[: -len("/api/v3")]
        return {"graphql": f"{root}/api/graphql", "uploads": f"{root}/api/uploads"}
    if host == "api.github.com":
        return {"graphql": f"{base}/graphql", "uploads": "https://uploads.github.com"}
    if host.startswith("api.") and host.endswith(".ghe.com"):  # GHE.com data residency
        return {"graphql": f"{base}/graphql",
                "uploads": f"{parts.scheme}://uploads.{host[len('api.'):]}"}
    return {"graphql": f"{base}/graphql", "uploads": base}


class Requester:
    """Sends requests to the GitHub API. Shared by every namespace on a client."""

    def __init__(self, auth: Optional[Auth] = None, *, base_url: str = "https://api.github.com",
                 api_version: Optional[str] = DEFAULT_API_VERSION, timeout: float = 30,
                 retries: int = 3, wait_on_rate_limit: bool = True,
                 max_rate_limit_wait: float = 900, rate_limit_retries: int = 3,
                 user_agent: Optional[str] = None, session: Optional[requests.Session] = None,
                 sleep: Callable[[float], None] = time.sleep):
        self.auth = auth or NoAuth()
        self.base_url = base_url.rstrip("/")
        urls = derive_urls(self.base_url)
        self.graphql_url = urls["graphql"]
        self.uploads_url = urls["uploads"]
        self.api_version = api_version
        self.timeout = timeout
        self.wait_on_rate_limit = wait_on_rate_limit
        self.max_rate_limit_wait = max_rate_limit_wait
        self.rate_limit_retries = rate_limit_retries
        self.user_agent = user_agent or f"octopy/{__version__} (+https://github.com/evanallen13/Octo-Py)"
        self._sleep = sleep
        self._trusted_hosts = {_host_of(self.base_url), _host_of(self.uploads_url),
                               _host_of(self.graphql_url)}
        self.session = session or requests.Session()
        if session is None and retries:
            retry = Retry(
                total=retries, connect=retries, read=retries, status=retries,
                backoff_factor=0.5, status_forcelist=(500, 502, 503, 504),
                allowed_methods=frozenset({"GET", "HEAD", "PUT", "DELETE", "OPTIONS"}),
                raise_on_status=False, respect_retry_after_header=False,
            )
            adapter = HTTPAdapter(max_retries=retry, pool_maxsize=16)
            self.session.mount("https://", adapter)
            self.session.mount("http://", adapter)
        self.last_response: Optional[OctoResponse] = None

    # -- helpers -----------------------------------------------------------
    def default_headers(self) -> Dict[str, str]:
        headers = {"Accept": "application/vnd.github+json", "User-Agent": self.user_agent}
        if self.api_version:
            headers["X-GitHub-Api-Version"] = self.api_version
        return headers

    def build_url(self, url_or_path: str, *, upload: bool = False) -> str:
        if url_or_path.startswith(("http://", "https://")):
            return url_or_path
        root = self.uploads_url if upload else self.base_url
        return f"{root}/{url_or_path.lstrip('/')}"

    @staticmethod
    def encode_params(params: Optional[Mapping[str, Any]]) -> Optional[Dict[str, Any]]:
        """Drop ``None`` values and turn booleans into ``true``/``false``."""
        if not params:
            return None
        out: Dict[str, Any] = {}
        for key, value in params.items():
            if value is None:
                continue
            if isinstance(value, bool):
                value = "true" if value else "false"
            elif isinstance(value, (list, tuple)):
                value = [("true" if v else "false") if isinstance(v, bool) else v for v in value]
            out[key] = value
        return out or None

    def _rate_limit_wait(self, resp: requests.Response, attempt: int) -> Optional[float]:
        """Seconds to wait if ``resp`` is a rate-limit response, else ``None``."""
        if resp.status_code not in (403, 429):
            return None
        retry_after = resp.headers.get("Retry-After")
        if retry_after:
            try:
                return max(float(retry_after), 1.0)
            except ValueError:
                pass
        if resp.headers.get("X-RateLimit-Remaining") == "0":
            reset = resp.headers.get("X-RateLimit-Reset")
            if reset:
                return max(float(reset) - time.time(), 0) + 1
            return 60.0
        text = (resp.text or "").lower()
        if "secondary rate limit" in text or "abuse" in text or resp.status_code == 429:
            return 60.0 * (2 ** attempt)  # GitHub: wait at least a minute, then back off
        return None

    # -- main entry point --------------------------------------------------
    def send(self, method: str, url: str, *, params: Optional[Mapping[str, Any]] = None,
             json: Any = _NO_BODY, data: Any = None, headers: Optional[Mapping[str, str]] = None,
             authorization: Any = _DEFAULT, upload: bool = False, stream: bool = False,
             raise_for_status: bool = True) -> OctoResponse:
        """Send one request and return a decoded :class:`OctoResponse`.

        Raises:
            GitHubError (or a subclass) for 4xx/5xx responses.
        """
        method = method.upper()
        full_url = self.build_url(url, upload=upload)
        merged = self.default_headers()
        if headers:
            merged.update(headers)
        # Only send credentials to GitHub hosts (download links point elsewhere).
        if _host_of(full_url) in self._trusted_hosts:
            auth_value = self.auth.authorization(self) if authorization is _DEFAULT else authorization
            if auth_value:
                merged["Authorization"] = auth_value
        kwargs: Dict[str, Any] = {"params": self.encode_params(params), "headers": merged,
                                  "timeout": self.timeout, "stream": stream}
        if json is not _NO_BODY:
            kwargs["json"] = json
        elif data is not None:
            kwargs["data"] = data

        attempt = 0
        while True:
            log.debug("%s %s", method, full_url)
            resp = self.session.request(method, full_url, **kwargs)
            wait = self._rate_limit_wait(resp, attempt)
            if wait is None:
                break
            if (self.wait_on_rate_limit and attempt < self.rate_limit_retries
                    and wait <= self.max_rate_limit_wait):
                log.warning("GitHub rate limit hit on %s %s; sleeping %.0fs", method, full_url, wait)
                self._sleep(wait)
                attempt += 1
                continue
            reset = resp.headers.get("X-RateLimit-Reset")
            raise RateLimitError(resp, _safe_decode(resp),
                                 reset_at=float(reset) if reset else None,
                                 retry_after=wait)

        body = None if stream else decode_body(resp)
        result = OctoResponse(resp, body)
        self.last_response = result
        if raise_for_status and resp.status_code >= 400:
            raise error_for(resp, body)
        return result

    def iter_pages(self, method: str, url: str, *, params: Optional[Mapping[str, Any]] = None,
                   headers: Optional[Mapping[str, str]] = None, json: Any = _NO_BODY,
                   max_pages: Optional[int] = None) -> Iterable[OctoResponse]:
        """Yield each page of a paginated endpoint by following ``Link: rel="next"``."""
        page = 0
        next_url: Optional[str] = url
        next_params = params
        while next_url:
            resp = self.send(method, next_url, params=next_params, headers=headers, json=json)
            yield resp
            page += 1
            if max_pages is not None and page >= max_pages:
                return
            next_url = resp.next_url
            next_params = None  # the next link already carries every query parameter


def _safe_decode(resp: requests.Response) -> Any:
    try:
        return decode_body(resp)
    except Exception:  # pragma: no cover - defensive
        return None


_PAGE_META_KEYS = {"total_count", "incomplete_results", "repository_selection", "total_commits",
                   "url", "html_url"}


def page_items(data: Any) -> list:
    """Pull the list of items out of one page.

    Most list endpoints return a JSON array. Some wrap it, e.g.
    ``{"total_count": 3, "workflow_runs": [...]}``; the single list inside is used.
    """
    if data is None:
        return []
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        lists = [k for k, v in data.items() if isinstance(v, list) and k not in _PAGE_META_KEYS]
        if len(lists) == 1:
            return data[lists[0]]
    return [data]
