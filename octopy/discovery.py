"""Find the right method for a GitHub endpoint without reading 1,600 signatures.

    >>> from octopy import find_operations
    >>> find_operations("GET /orgs/{org}/repos")[0]["call"]
    'gh.repos.list_for_org'

Also available on the command line: ``python -m octopy find <route or words>``.
"""
from __future__ import annotations

import importlib
import inspect
import re
from typing import Any, Callable, Dict, List, Optional

from .rest import NAMESPACES, OPERATIONS

_SKIP_PARAMS = {"self", "headers", "extra"}


def _method(attr: str, name: str) -> Callable[..., Any]:
    module, cls, _ = NAMESPACES[attr]
    mod = importlib.import_module(f"octopy.rest.{module}")
    return getattr(getattr(mod, cls), name)


def _signature(fn: Callable[..., Any]) -> str:
    parts: List[str] = []
    star = False
    for p in inspect.signature(fn).parameters.values():
        if p.name in _SKIP_PARAMS:
            continue
        if p.kind is p.KEYWORD_ONLY and not star:
            parts.append("*")
            star = True
        parts.append(p.name if p.default is p.empty else f"{p.name}=...")
    return "(" + ", ".join(parts) + ")"


def _summary(fn: Callable[..., Any]) -> str:
    doc = inspect.getdoc(fn) or ""
    return doc.splitlines()[0].rstrip(".") if doc else ""


def describe(target: str) -> Dict[str, Any]:
    """Details for one operation.

    Args:
        target: ``"repos.list_for_org"``, ``"gh.repos.list_for_org"`` or an
            operationId such as ``"repos/list-for-org"``.
    """
    key = target.strip()
    if key.startswith("gh."):
        key = key[3:]
    key = key.rstrip("()")
    if key in OPERATIONS:
        attr, name = OPERATIONS[key]
    elif "." in key:
        attr, name = key.split(".", 1)
    else:
        raise KeyError(f"Use 'namespace.method' or an operationId, not {target!r}")
    if attr not in NAMESPACES:
        raise KeyError(f"Unknown namespace {attr!r}")
    fn = _method(attr, name)
    ep = fn.endpoint
    return {
        "call": f"gh.{attr}.{name}",
        "signature": f"gh.{attr}.{name}{_signature(fn)}",
        "http": f"{ep.method} {ep.path}",
        "operation_id": ep.operation_id,
        "summary": _summary(fn),
        "docs_url": ep.docs_url,
        "paginated": "per_page" in ep.query or "page" in ep.query,
        "doc": inspect.getdoc(fn) or "",
    }


def find_operations(query: str, limit: Optional[int] = 20) -> List[Dict[str, Any]]:
    """Search every REST operation by route, operationId, method name or summary.

    All words in ``query`` must match (case-insensitive). Routes can be given with
    or without the HTTP verb and with real values or ``{placeholders}``:
    ``"GET /orgs/{org}/repos"``, ``"/repos/octocat/hello/pulls"``, ``"create issue comment"``.

    Returns:
        Dicts with ``call``, ``signature``, ``http``, ``operation_id``, ``summary``,
        ``docs_url`` and ``paginated``, best matches first.
    """
    words = [w for w in query.lower().split() if w]
    if not words:
        return []
    verb = words[0].upper() if words[0].upper() in {"GET", "POST", "PUT", "PATCH", "DELETE",
                                                     "HEAD"} else None
    route_words = [w for w in words if w.startswith("/")]
    scored = []
    for op_id, (attr, name) in OPERATIONS.items():
        fn = _method(attr, name)
        ep = fn.endpoint
        summary = _summary(fn)
        hay = " ".join([op_id, f"gh.{attr}.{name}", name.replace("_", " "), ep.method, ep.path,
                        summary]).lower()
        route_level = min((_route_match(r, ep.path) for r in route_words), default=0)
        plain = [w for w in words if not w.startswith("/") and w.upper() != verb]
        if route_words and not route_level:
            continue
        if verb and ep.method != verb:
            continue
        if not all(w in hay for w in plain):
            continue
        score = 0
        score += {2: 100, 1: 30}.get(route_level, 0)
        exact = query.strip().lower().rstrip("()")
        if exact in (op_id, f"{attr}.{name}", f"gh.{attr}.{name}"):
            score += 1000
        score += sum(10 for w in plain if w in name or w in attr)
        score -= len(ep.path) / 1000  # prefer shorter routes on ties
        scored.append((score, route_level, op_id, attr, name))
    if any(t[1] == 2 for t in scored):  # exact route matches found: drop partial ones
        scored = [t for t in scored if t[1] == 2]
    scored.sort(key=lambda t: (-t[0], t[2]))
    results = [describe(f"{attr}.{name}") for _, _, _, attr, name in scored[:limit]]
    for r in results:
        r.pop("doc", None)
    return results


def _route_match(query_path: str, template: str) -> int:
    """2 if ``/orgs/acme/repos`` or ``/orgs/{org}/repos`` is exactly ``/orgs/{org}/repos``,
    1 if it is part of the route, else 0."""
    q = query_path.lower().rstrip("/")
    t = template.lower()
    if q == t or re.match("^" + re.sub(r"\\\{[^}]+\\\}", "[^/]+", re.escape(t)) + "$", q):
        return 2
    return 1 if q in t else 0
