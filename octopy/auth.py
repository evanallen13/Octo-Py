"""Authentication strategies.

* :class:`TokenAuth` – personal access tokens (classic or fine-grained), OAuth
  tokens, ``GITHUB_TOKEN`` in Actions, or any pre-minted installation token.
* :class:`AppAuth` – authenticate *as a GitHub App* with a short-lived JWT.
  Needed for ``/app/...`` endpoints (``gh.apps.list_installations()`` etc.).
* :class:`AppInstallationAuth` – authenticate *as an installation* of a GitHub
  App. Installation tokens expire after one hour; this class refreshes them
  automatically, so long-running jobs keep working.

The App classes need PyJWT with crypto support: ``pip install "Evan-Octo-Py[app]"``.
"""
from __future__ import annotations

import os
import threading
import time
from datetime import datetime
from typing import TYPE_CHECKING, Any, Dict, List, Optional, Union

from .exceptions import ConfigurationError

if TYPE_CHECKING:  # pragma: no cover
    from ._http import Requester


class Auth:
    """Base class. Subclasses return the value of the ``Authorization`` header."""

    def authorization(self, requester: "Requester") -> Optional[str]:
        raise NotImplementedError

    def describe(self) -> str:
        return type(self).__name__


class NoAuth(Auth):
    """Unauthenticated access (60 requests/hour on github.com)."""

    def authorization(self, requester: "Requester") -> Optional[str]:
        return None


class TokenAuth(Auth):
    """A static bearer token (PAT, OAuth token, ``GITHUB_TOKEN``...)."""

    def __init__(self, token: str):
        if not token:
            raise ConfigurationError("TokenAuth needs a non-empty token")
        self.token = token

    def authorization(self, requester: "Requester") -> Optional[str]:
        return f"Bearer {self.token}"

    def __repr__(self) -> str:  # never leak the token
        return "TokenAuth(token='***')"


def _load_private_key(private_key: Optional[str], key_path: Optional[str]) -> str:
    if private_key:
        return private_key
    path = os.path.normpath(os.path.expanduser(key_path or "./app_key.pem"))
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return fh.read()
    except FileNotFoundError as exc:
        raise ConfigurationError(
            f"GitHub App private key not found at {path!r}. Pass private_key=... or key_path=..."
        ) from exc


class AppAuth(Auth):
    """Authenticate as the GitHub App itself using a JWT (valid ~10 minutes).

    Args:
        app_id: The App ID or Client ID.
        private_key: The PEM private key contents.
        key_path: Path to the PEM file (used when ``private_key`` isn't given).
    """

    #: Seconds a JWT is valid for (GitHub's maximum is 600).
    JWT_TTL = 540

    def __init__(self, app_id: Union[int, str], private_key: Optional[str] = None,
                 key_path: Optional[str] = None):
        if not app_id:
            raise ConfigurationError("AppAuth needs an app_id")
        self.app_id = str(app_id)
        self.private_key = _load_private_key(private_key, key_path)
        self._jwt: Optional[str] = None
        self._jwt_expires = 0.0
        self._lock = threading.Lock()

    def jwt(self) -> str:
        """Return a cached JWT, minting a new one shortly before expiry."""
        with self._lock:
            now = time.time()
            if self._jwt and now < self._jwt_expires - 60:
                return self._jwt
            try:
                import jwt  # PyJWT
            except ImportError as exc:  # pragma: no cover - exercised manually
                raise ConfigurationError(
                    'GitHub App auth needs PyJWT: pip install "Evan-Octo-Py[app]"'
                ) from exc
            issued = int(now) - 60  # allow for clock drift
            payload = {"iat": issued, "exp": issued + self.JWT_TTL, "iss": self.app_id}
            token = jwt.encode(payload, self.private_key, algorithm="RS256")
            self._jwt = token if isinstance(token, str) else token.decode()
            self._jwt_expires = issued + self.JWT_TTL
            return self._jwt

    def authorization(self, requester: "Requester") -> Optional[str]:
        return f"Bearer {self.jwt()}"

    def __repr__(self) -> str:
        return f"AppAuth(app_id={self.app_id!r})"


class AppInstallationAuth(Auth):
    """Authenticate as an installation of a GitHub App, refreshing tokens as needed.

    The installation is resolved in this order: ``installation_id`` if given,
    else the installation on ``org``, else the installation on ``owner/repo``,
    else the App's only installation (an error is raised if it has several).

    Args:
        app_id: The App ID or Client ID.
        private_key / key_path: The App's PEM private key.
        installation_id: Use this installation directly.
        org: Look up the App's installation on this organization.
        owner, repo: Look up the App's installation on this repository.
        repositories: Optionally scope tokens to these repository names.
        permissions: Optionally scope tokens to these permissions,
            e.g. ``{"contents": "read"}``.
    """

    #: Refresh the installation token when it has less than this many seconds left.
    REFRESH_MARGIN = 300

    def __init__(self, app_id: Union[int, str], private_key: Optional[str] = None,
                 key_path: Optional[str] = None, installation_id: Optional[int] = None,
                 org: Optional[str] = None, owner: Optional[str] = None,
                 repo: Optional[str] = None, repositories: Optional[List[str]] = None,
                 permissions: Optional[Dict[str, str]] = None):
        self.app = AppAuth(app_id, private_key=private_key, key_path=key_path)
        self.installation_id = installation_id
        self.org = org
        self.owner = owner
        self.repo = repo
        self.repositories = repositories
        self.permissions = permissions
        self._token: Optional[str] = None
        self._expires_at = 0.0
        self._lock = threading.Lock()

    @property
    def app_id(self) -> str:
        return self.app.app_id

    def _app_get(self, requester: "Requester", path: str) -> Any:
        return requester.send("GET", path, authorization=self.app.authorization(requester)).data

    def resolve_installation_id(self, requester: "Requester") -> int:
        if self.installation_id:
            return int(self.installation_id)
        if self.org:
            data = self._app_get(requester, f"/orgs/{self.org}/installation")
        elif self.owner and self.repo:
            data = self._app_get(requester, f"/repos/{self.owner}/{self.repo}/installation")
        else:
            installs = self._app_get(requester, "/app/installations?per_page=100")
            if not installs:
                raise ConfigurationError("This GitHub App has no installations")
            if len(installs) > 1:
                accounts = ", ".join(i.get("account", {}).get("login", "?") for i in installs)
                raise ConfigurationError(
                    f"This GitHub App has {len(installs)} installations ({accounts}); "
                    "pass org=..., or installation_id=..., to pick one"
                )
            data = installs[0]
        self.installation_id = int(data["id"])
        return self.installation_id

    def token(self, requester: "Requester") -> str:
        """Return a valid installation token, minting a new one if needed."""
        with self._lock:
            if self._token and time.time() < self._expires_at - self.REFRESH_MARGIN:
                return self._token
            installation_id = self.resolve_installation_id(requester)
            body: Dict[str, Any] = {}
            if self.repositories:
                body["repositories"] = self.repositories
            if self.permissions:
                body["permissions"] = self.permissions
            data = requester.send(
                "POST", f"/app/installations/{installation_id}/access_tokens",
                json=body or None, authorization=self.app.authorization(requester),
            ).data
            self._token = data["token"]
            self._expires_at = _parse_iso8601(data.get("expires_at")) or (time.time() + 3600)
            return self._token

    def authorization(self, requester: "Requester") -> Optional[str]:
        return f"Bearer {self.token(requester)}"

    def __repr__(self) -> str:
        return (f"AppInstallationAuth(app_id={self.app_id!r}, "
                f"installation_id={self.installation_id!r}, org={self.org!r})")


def _parse_iso8601(value: Optional[str]) -> Optional[float]:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp()
    except ValueError:
        return None
