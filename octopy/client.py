"""The :class:`OctoPy` client."""
from __future__ import annotations

import json as _json
import os
import re
from typing import Any, Callable, Dict, Iterator, List, Mapping, Optional, Union
from urllib.parse import quote

import requests

from ._http import (_NO_BODY, DEFAULT_API_VERSION, LEGACY_API_VERSION, OctoResponse, Requester,
                    page_items)
from ._legacy import LegacyMixin
from .auth import AppAuth, AppInstallationAuth, Auth, NoAuth, TokenAuth
from .exceptions import ConfigurationError, GraphQLError
from .rest import OPERATIONS, RestNamespaces
from .rest._base import PreparedCall

_AUTO: Any = object()
_ROUTE = re.compile(r"^\s*(GET|POST|PUT|PATCH|DELETE|HEAD|OPTIONS)\s+(\S+)\s*$", re.I)


class OctoPy(LegacyMixin, RestNamespaces):
    """A client for the whole GitHub REST API (plus GraphQL).

    Every REST operation GitHub documents is available as
    ``gh.<namespace>.<method>(...)``, e.g. ``gh.repos.get("octocat", "hello-world")``
    or ``gh.actions.list_workflow_runs_for_repo(owner, repo, status="failure")``.
    See ``docs/ENDPOINTS.md`` for the full list.

    Args:
        token: A PAT, OAuth token, ``GITHUB_TOKEN`` or installation token.
        org: Default organization (used by the convenience methods).
        enterprise: Default enterprise slug (used by the convenience methods).
        app_id: GitHub App ID/Client ID - authenticate as an App installation
            instead of with ``token``.
        key_path: Path to the App's private key (default ``./app_key.pem``).
        repo: Default repository name (used by repo-level convenience methods).
        private_key: The App's PEM private key as a string (instead of ``key_path``).
        installation_id: App installation to use. If omitted, the installation on
            ``org`` is looked up.
        auth: Any :class:`~octopy.auth.Auth` instance; overrides the options above.
        base_url: ``https://api.github.com`` (default), ``https://api.<sub>.ghe.com``
            for GHE.com, or ``https://<host>/api/v3`` for GitHub Enterprise Server.
        api_version: ``X-GitHub-Api-Version`` to send. Defaults to the newest version
            (``2026-03-10``), or ``2022-11-28`` for GHES URLs. ``None`` sends no header.
        timeout: Seconds before a request times out.
        retries: Automatic retries for connection errors and 5xx on idempotent calls.
        wait_on_rate_limit: Sleep and retry when rate limited (up to
            ``max_rate_limit_wait`` seconds); otherwise raise ``RateLimitError``.
        session: Bring your own :class:`requests.Session` (proxies, custom CA...).
    """

    def __init__(self, token: Optional[str] = None, org: Optional[str] = None,
                 enterprise: Optional[str] = None, app_id: Optional[Union[int, str]] = None,
                 key_path: Optional[str] = None, *, repo: Optional[str] = None,
                 private_key: Optional[str] = None, installation_id: Optional[int] = None,
                 auth: Optional[Auth] = None, base_url: str = "https://api.github.com",
                 api_version: Optional[str] = _AUTO, timeout: float = 30, retries: int = 3,
                 wait_on_rate_limit: bool = True, max_rate_limit_wait: float = 900,
                 user_agent: Optional[str] = None, session: Optional[requests.Session] = None):
        self.org = org
        self.enterprise = enterprise
        self.repo = repo
        self.app_id = str(app_id) if app_id else None
        self.key_path = key_path or os.path.normpath(os.path.expanduser("./app_key.pem"))
        if auth is None:
            if token:
                auth = TokenAuth(token)
            elif app_id:
                auth = AppInstallationAuth(app_id, private_key=private_key, key_path=self.key_path,
                                           installation_id=installation_id, org=org)
            else:
                auth = NoAuth()
        if api_version is _AUTO:
            api_version = (LEGACY_API_VERSION if base_url.rstrip("/").endswith("/api/v3")
                           else DEFAULT_API_VERSION)
        self._requester = Requester(
            auth, base_url=base_url, api_version=api_version, timeout=timeout, retries=retries,
            wait_on_rate_limit=wait_on_rate_limit, max_rate_limit_wait=max_rate_limit_wait,
            user_agent=user_agent, session=session)

    # ------------------------------------------------------------------ construction
    @classmethod
    def from_env(cls, **overrides: Any) -> "OctoPy":
        """Build a client from environment variables.

        Reads ``GITHUB_TOKEN`` (or ``GH_TOKEN``), ``GITHUB_ORG``, ``GITHUB_ENTERPRISE``,
        ``GITHUB_REPO`` and ``GITHUB_API_URL`` (set automatically in GitHub Actions,
        so the same code works on GHES runners). Keyword arguments win.
        """
        env = {
            "token": os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN"),
            "org": os.getenv("GITHUB_ORG"),
            "enterprise": os.getenv("GITHUB_ENTERPRISE"),
            "repo": os.getenv("GITHUB_REPO"),
        }
        if os.getenv("GITHUB_API_URL"):
            env["base_url"] = os.environ["GITHUB_API_URL"]
        env.update(overrides)
        return cls(**{k: v for k, v in env.items() if v is not None})

    def as_app(self) -> "OctoPy":
        """A client authenticated as the GitHub App itself (JWT), for ``/app`` endpoints."""
        auth = self.auth
        app = auth.app if isinstance(auth, AppInstallationAuth) else auth
        if not isinstance(app, AppAuth):
            raise ConfigurationError("as_app() needs a client created with app_id=...")
        return self._clone(app)

    def as_installation(self, installation_id: Optional[int] = None,
                        org: Optional[str] = None) -> "OctoPy":
        """A client for another installation of the same GitHub App."""
        auth = self.auth
        app = auth.app if isinstance(auth, AppInstallationAuth) else auth
        if not isinstance(app, AppAuth):
            raise ConfigurationError("as_installation() needs a client created with app_id=...")
        new_auth = AppInstallationAuth(app.app_id, private_key=app.private_key,
                                       installation_id=installation_id, org=org or self.org)
        clone = self._clone(new_auth)
        clone.org = org or self.org
        return clone

    def _clone(self, auth: Auth) -> "OctoPy":
        r = self._requester
        return type(self)(org=self.org, enterprise=self.enterprise, repo=self.repo, auth=auth,
                          base_url=r.base_url, api_version=r.api_version, timeout=r.timeout,
                          wait_on_rate_limit=r.wait_on_rate_limit,
                          max_rate_limit_wait=r.max_rate_limit_wait, user_agent=r.user_agent,
                          session=r.session)

    # ------------------------------------------------------------------ properties
    @property
    def auth(self) -> Auth:
        return self._requester.auth

    @property
    def base_url(self) -> str:
        return self._requester.base_url

    @property
    def api_version(self) -> Optional[str]:
        return self._requester.api_version

    @property
    def token(self) -> Optional[str]:
        """The bearer token currently in use (minting an installation token if needed)."""
        value = self.auth.authorization(self._requester)
        return value.split(" ", 1)[1] if value else None

    @property
    def headers(self) -> Dict[str, str]:
        """Headers sent with every request (kept for backwards compatibility)."""
        headers = self._requester.default_headers()
        value = self.auth.authorization(self._requester)
        if value:
            headers["Authorization"] = value
        return headers

    @property
    def last_response(self) -> Optional[OctoResponse]:
        """The most recent response (status, headers, rate-limit info)."""
        return self._requester.last_response

    def create_token(self) -> str:
        """Mint (or reuse) a GitHub App installation token. Kept for backwards compatibility."""
        if not isinstance(self.auth, AppInstallationAuth):
            raise ConfigurationError("create_token() needs a client created with app_id=...")
        return self.auth.token(self._requester)

    # ------------------------------------------------------------------ raw requests
    def _send(self, prepared: PreparedCall) -> OctoResponse:
        return self._requester.send(prepared.method, prepared.url, **prepared.send_kwargs())

    def request(self, route: str, *, params: Optional[Mapping[str, Any]] = None,
                json: Any = _NO_BODY, data: Any = None, headers: Optional[Mapping[str, str]] = None,
                **fields: Any) -> OctoResponse:
        """Call any endpoint by route, Octokit-style.

        ``{placeholders}`` in the route are filled from ``fields``; remaining fields go
        in the query string for GET/HEAD/DELETE and the JSON body otherwise. Absolute
        URLs (e.g. hypermedia ``upload_url`` values) are accepted too.

        Example:
            >>> gh.request("GET /repos/{owner}/{repo}/topics", owner="octocat", repo="hello-world").data

        Returns:
            :class:`~octopy._http.OctoResponse` with ``.data``, ``.status_code`` and ``.headers``.
        """
        method, url, rest = self._fill_route(route, fields)
        query = dict(params or {})
        body = json
        if rest:
            if method in ("GET", "HEAD", "DELETE") and json is _NO_BODY:
                query.update(rest)
            else:
                body = {**(json if isinstance(json, dict) else {}), **rest}
        return self._requester.send(method, url, params=query or None, json=body, data=data,
                                    headers=headers)

    @staticmethod
    def _fill_route(route: str, fields: Dict[str, Any]):
        match = _ROUTE.match(route)
        method, url = (match.group(1).upper(), match.group(2)) if match else ("GET", route.strip())
        url = re.sub(r"\{\?[^}]*\}", "", url)  # drop RFC 6570 query templates like {?name,label}
        rest = dict(fields)

        def fill(m: "re.Match[str]") -> str:
            key = m.group(1)
            if key not in rest:
                raise TypeError(f"{route}: missing value for {{{key}}}")
            return quote(str(rest.pop(key)), safe="/")

        url = re.sub(r"\{([^}?]+)\}", fill, url)
        return method, url, rest

    def operation(self, operation_id: str) -> Callable[..., Any]:
        """Look up a method by GitHub's ``operationId`` (as shown in the OpenAPI spec).

        Example:
            >>> gh.operation("repos/get")("octocat", "hello-world")
        """
        try:
            namespace, method = OPERATIONS[operation_id]
        except KeyError:
            raise KeyError(f"Unknown operationId {operation_id!r}") from None
        return getattr(getattr(self, namespace), method)

    # ------------------------------------------------------------------ pagination
    def iter_pages(self, method_or_route: Union[str, Callable[..., Any]], *args: Any,
                   max_pages: Optional[int] = None, **kwargs: Any) -> Iterator[OctoResponse]:
        """Yield each page (an :class:`OctoResponse`) of a paginated endpoint."""
        if isinstance(method_or_route, str):
            method, url, rest = self._fill_route(method_or_route, kwargs)
            rest.setdefault("per_page", 100)
            yield from self._requester.iter_pages(method, url, params=rest, max_pages=max_pages)
            return
        func = getattr(method_or_route, "__func__", None)
        prepare = getattr(func, "prepare", None)
        if prepare is None:
            raise TypeError("paginate() takes a generated API method (e.g. gh.repos.list_for_org) "
                            "or a route string (e.g. 'GET /orgs/{org}/repos')")
        if "per_page" in func.endpoint.query and "per_page" not in kwargs:
            kwargs["per_page"] = 100
        prepared: PreparedCall = prepare(method_or_route.__self__, *args, **kwargs)
        send = prepared.send_kwargs()
        yield from self._requester.iter_pages(
            prepared.method, prepared.url, params=send.get("params"),
            headers=send.get("headers"), json=send.get("json", _NO_BODY), max_pages=max_pages)

    def paginate(self, method_or_route: Union[str, Callable[..., Any]], *args: Any,
                 max_pages: Optional[int] = None, **kwargs: Any) -> Iterator[Any]:
        """Iterate over every item of a paginated endpoint, following ``Link`` headers.

        Wrapped responses such as ``{"total_count": .., "workflow_runs": [...]}`` are
        unwrapped automatically. ``per_page`` defaults to 100.

        Examples:
            >>> for repo in gh.paginate(gh.repos.list_for_org, org="my-org"): ...
            >>> runs = list(gh.paginate(gh.actions.list_workflow_runs_for_repo, "o", "r"))
            >>> list(gh.paginate("GET /orgs/{org}/members", org="my-org"))
        """
        for page in self.iter_pages(method_or_route, *args, max_pages=max_pages, **kwargs):
            yield from page_items(page.data)

    # ------------------------------------------------------------------ GraphQL
    def graphql(self, query: str, variables: Optional[Mapping[str, Any]] = None,
                **more_variables: Any) -> Any:
        """Run a GraphQL query or mutation and return its ``data``.

        Raises:
            GraphQLError: if the response contains ``errors``.
        """
        payload: Dict[str, Any] = {"query": query}
        merged = {**(variables or {}), **more_variables}
        if merged:
            payload["variables"] = merged
        resp = self._requester.send("POST", self._requester.graphql_url, json=payload)
        body = resp.data if isinstance(resp.data, dict) else {}
        if body.get("errors"):
            raise GraphQLError(body["errors"], body.get("data"))
        return body.get("data")

    def graphql_paginate(self, query: str, variables: Optional[Mapping[str, Any]] = None, *,
                         path: Optional[str] = None, cursor_variable: str = "cursor",
                         max_pages: Optional[int] = None) -> Iterator[Any]:
        """Iterate over the nodes of a GraphQL connection, page by page.

        The query must declare ``$cursor: String`` (or ``cursor_variable``), pass it as
        ``after: $cursor``, and select ``pageInfo { hasNextPage endCursor }``. The
        connection is found automatically, or give a dotted ``path`` such as
        ``"organization.repositories"``.
        """
        current = dict(variables or {})
        pages = 0
        while True:
            data = self.graphql(query, current)
            conn = _dig(data, path) if path else _find_connection(data)
            if not isinstance(conn, dict):
                raise ConfigurationError("No connection with pageInfo found in the GraphQL response")
            if "nodes" in conn:
                yield from conn["nodes"] or []
            else:
                yield from (edge.get("node") for edge in conn.get("edges") or [])
            pages += 1
            info = conn.get("pageInfo") or {}
            if not info.get("hasNextPage") or (max_pages is not None and pages >= max_pages):
                return
            current[cursor_variable] = info.get("endCursor")

    # ------------------------------------------------------------------ misc helpers
    def download(self, url: str, **kwargs: Any) -> Any:
        """GET an absolute URL (e.g. a report ``download_link``). Credentials are only
        sent to GitHub API hosts, never to third-party storage."""
        return self._requester.send("GET", url, **kwargs).data

    def close(self) -> None:
        self._requester.session.close()

    def __enter__(self) -> "OctoPy":
        return self

    def __exit__(self, *exc: Any) -> None:
        self.close()

    def __repr__(self) -> str:
        return (f"OctoPy(base_url={self.base_url!r}, org={self.org!r}, "
                f"auth={self.auth!r}, api_version={self.api_version!r})")


def parse_ndjson(payload: Union[bytes, str, None]) -> List[Any]:
    """Parse newline-delimited JSON (the format of Copilot usage-metrics reports)."""
    if not payload:
        return []
    text = payload.decode("utf-8") if isinstance(payload, bytes) else payload
    text = text.strip()
    if text.startswith("["):
        return _json.loads(text)
    return [_json.loads(line) for line in text.splitlines() if line.strip()]


def _dig(data: Any, path: str) -> Any:
    for part in path.split("."):
        data = data.get(part) if isinstance(data, dict) else None
    return data


def _find_connection(data: Any) -> Any:
    if isinstance(data, dict):
        if "pageInfo" in data:
            return data
        for value in data.values():
            found = _find_connection(value)
            if found is not None:
                return found
    return None
