"""Exception types raised by OctoPy.

Every HTTP error is a subclass of :class:`requests.HTTPError`, so code that
already does ``except requests.HTTPError`` keeps working.
"""
from __future__ import annotations

from typing import Any, Optional

import requests


class OctoPyError(Exception):
    """Base class for errors raised by OctoPy that are not HTTP errors."""


class ConfigurationError(OctoPyError):
    """The client was configured incorrectly (missing org, key, etc.)."""


class EndpointRetiredError(OctoPyError):
    """A legacy convenience method points at an endpoint GitHub has shut down."""


class GitHubError(requests.HTTPError):
    """An error response from the GitHub API.

    Attributes:
        status: HTTP status code.
        message: The ``message`` field from GitHub's error body (if any).
        errors: The ``errors`` list from GitHub's error body (if any).
        documentation_url: Link to the relevant GitHub docs page (if any).
        request_id: The ``X-GitHub-Request-Id`` header, useful for GitHub support.
        data: The decoded response body.
    """

    def __init__(self, response: requests.Response, data: Any = None):
        self.status: int = response.status_code
        self.data = data
        body = data if isinstance(data, dict) else {}
        self.message: str = body.get("message") or response.reason or ""
        self.errors: list = body.get("errors") or []
        self.documentation_url: Optional[str] = body.get("documentation_url")
        self.request_id: Optional[str] = response.headers.get("X-GitHub-Request-Id")
        req = response.request
        where = f"{req.method} {req.url}" if req is not None else response.url
        text = f"{self.status} {self.message} ({where})"
        if self.errors:
            text += f" errors={self.errors}"
        if self.documentation_url:
            text += f" docs={self.documentation_url}"
        super().__init__(text, response=response)


class BadRequestError(GitHubError):
    """400 Bad Request."""


class UnauthorizedError(GitHubError):
    """401 – the token is missing, invalid or expired."""


class ForbiddenError(GitHubError):
    """403 – the token lacks permission (and it's not a rate limit)."""


class NotFoundError(GitHubError):
    """404 – the resource doesn't exist *or* the token can't see it."""


class ConflictError(GitHubError):
    """409 Conflict."""


class GoneError(GitHubError):
    """410 – the resource or API version has been removed."""


class ValidationError(GitHubError):
    """422 – the request body or parameters failed validation."""


class RateLimitError(GitHubError):
    """403/429 caused by a primary or secondary rate limit.

    Attributes:
        reset_at: Unix timestamp when the primary limit resets (if known).
        retry_after: Seconds GitHub asked us to wait (if known).
    """

    def __init__(self, response: requests.Response, data: Any = None,
                 reset_at: Optional[float] = None, retry_after: Optional[float] = None):
        self.reset_at = reset_at
        self.retry_after = retry_after
        super().__init__(response, data)


class ServerError(GitHubError):
    """5xx – GitHub had a problem. Usually safe to retry later."""


class GraphQLError(OctoPyError):
    """The GraphQL API returned an ``errors`` array.

    Attributes:
        errors: The list of GraphQL error objects.
        data: Any partial ``data`` returned alongside the errors.
    """

    def __init__(self, errors: list, data: Any = None):
        self.errors = errors
        self.data = data
        messages = "; ".join(str(e.get("message", e)) for e in errors)
        super().__init__(messages or "GraphQL request failed")


_STATUS_MAP = {
    400: BadRequestError,
    401: UnauthorizedError,
    403: ForbiddenError,
    404: NotFoundError,
    409: ConflictError,
    410: GoneError,
    422: ValidationError,
}


def error_for(response: requests.Response, data: Any = None) -> GitHubError:
    """Return the most specific :class:`GitHubError` for a failed response."""
    if response.status_code >= 500:
        return ServerError(response, data)
    return _STATUS_MAP.get(response.status_code, GitHubError)(response, data)
