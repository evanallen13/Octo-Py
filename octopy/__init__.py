"""OctoPy - a Python client for the entire GitHub REST API (and GraphQL).

    >>> from octopy import OctoPy
    >>> gh = OctoPy(token="ghp_...", org="my-org")
    >>> gh.repos.get("octocat", "hello-world")["stargazers_count"]
    >>> for run in gh.paginate(gh.actions.list_workflow_runs_for_repo, "my-org", "api"):
    ...     print(run["id"], run["conclusion"])

Find a method for any endpoint: ``python -m octopy find GET /orgs/{org}/repos``.
Guide for AI coding agents: ``python -m octopy guide`` (or AGENT_GUIDE.md in this package).
"""
from ._http import DEFAULT_API_VERSION, LEGACY_API_VERSION, OctoResponse
from ._version import __version__
from .auth import AppAuth, AppInstallationAuth, Auth, NoAuth, TokenAuth
from .client import OctoPy, parse_ndjson
from .discovery import describe, find_operations
from .exceptions import (BadRequestError, ConfigurationError, ConflictError,
                         EndpointRetiredError, ForbiddenError, GitHubError, GoneError,
                         GraphQLError, NotFoundError, OctoPyError, RateLimitError, ServerError,
                         UnauthorizedError, ValidationError)
from .rest import NOT_SET
from .rest._meta import API_VERSION as SPEC_API_VERSION
from .rest._meta import OPERATION_COUNT
from .webhooks import parse_event, verify_signature

GitHub = OctoPy  # alias

__all__ = [
    "OctoPy", "GitHub", "OctoResponse", "NOT_SET", "parse_ndjson",
    "Auth", "NoAuth", "TokenAuth", "AppAuth", "AppInstallationAuth",
    "OctoPyError", "ConfigurationError", "EndpointRetiredError", "GitHubError",
    "BadRequestError", "UnauthorizedError", "ForbiddenError", "NotFoundError", "ConflictError",
    "GoneError", "ValidationError", "RateLimitError", "ServerError", "GraphQLError",
    "verify_signature", "parse_event", "find_operations", "describe", "DEFAULT_API_VERSION", "LEGACY_API_VERSION",
    "SPEC_API_VERSION", "OPERATION_COUNT", "__version__",
]
