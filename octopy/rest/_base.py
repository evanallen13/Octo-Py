"""Machinery shared by the generated REST namespaces.

Each generated method is a plain Python function with a real signature and
docstring (so IDEs autocomplete it), wrapped by :func:`endpoint`, which turns
the call's arguments into an HTTP request.
"""
from __future__ import annotations

import functools
import inspect
from typing import TYPE_CHECKING, Any, Callable, Dict, Mapping, Optional, Tuple
from urllib.parse import quote

if TYPE_CHECKING:  # pragma: no cover
    from ..client import OctoPy


class _NotSet:
    """Sentinel for "argument not given" (so ``None`` can be sent as JSON null)."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __repr__(self) -> str:
        return "NOT_SET"

    def __bool__(self) -> bool:
        return False


#: Default for optional body fields. Leave a field as ``NOT_SET`` to omit it;
#: pass ``None`` to send an explicit JSON ``null`` (e.g. to clear a milestone).
NOT_SET: Any = _NotSet()

_RESERVED = ("self", "headers", "extra")


class PreparedCall:
    """Everything needed to send one request."""

    __slots__ = ("method", "url", "params", "json", "data", "headers", "upload", "has_json")

    def __init__(self, method: str, url: str, params: Dict[str, Any], json: Any, data: Any,
                 headers: Optional[Dict[str, str]], upload: bool, has_json: bool):
        self.method = method
        self.url = url
        self.params = params
        self.json = json
        self.data = data
        self.headers = headers
        self.upload = upload
        self.has_json = has_json

    def send_kwargs(self) -> Dict[str, Any]:
        kwargs: Dict[str, Any] = {"params": self.params, "headers": self.headers,
                                  "upload": self.upload}
        if self.has_json:
            kwargs["json"] = self.json
        elif self.data is not None:
            kwargs["data"] = self.data
        return kwargs


class Endpoint:
    """Static description of one REST operation (built by the generator)."""

    __slots__ = ("method", "path", "operation_id", "path_params", "query", "body", "rename",
                 "raw", "upload", "docs_url")

    def __init__(self, method: str, path: str, operation_id: str, *,
                 query: Tuple[str, ...] = (), body: Tuple[str, ...] = (),
                 rename: Optional[Mapping[str, str]] = None, raw: Optional[str] = None,
                 upload: bool = False, docs_url: Optional[str] = None):
        self.method = method
        self.path = path
        self.operation_id = operation_id
        self.query = query
        self.body = body
        self.rename = dict(rename or {})
        self.raw = raw  # content type of a raw ``data`` body, if the operation takes one
        self.upload = upload
        self.docs_url = docs_url
        # Renames of query/body fields must not capture a path parameter of the same name.
        api_to_py = {v: k for k, v in self.rename.items() if k not in query and k not in body}
        names = []
        for segment in path.split("{")[1:]:
            api_name = segment.split("}", 1)[0]
            names.append((api_to_py.get(api_name, api_name), api_name))
        self.path_params: Tuple[Tuple[str, str], ...] = tuple(names)

    def api_name(self, py_name: str) -> str:
        return self.rename.get(py_name, py_name)

    def prepare(self, args: Mapping[str, Any], extra: Optional[Mapping[str, Any]] = None,
                headers: Optional[Mapping[str, str]] = None) -> PreparedCall:
        url = self.path
        for py_name, api_name in self.path_params:
            value = args.get(py_name)
            if value is None or value is NOT_SET:
                raise TypeError(f"{self.operation_id}: missing path parameter {py_name!r}")
            url = url.replace("{" + api_name + "}", quote(str(value), safe="/"))

        params: Dict[str, Any] = {}
        for py_name in self.query:
            value = args.get(py_name)
            if value is not None and value is not NOT_SET:
                params[self.api_name(py_name)] = value

        body: Dict[str, Any] = {}
        for py_name in self.body:
            value = args.get(py_name, NOT_SET)
            if value is not NOT_SET:
                body[self.api_name(py_name)] = value

        takes_body = bool(self.body) or self.raw == "application/json"
        if extra:
            (body if takes_body else params).update(extra)

        merged_headers = dict(headers) if headers else {}
        data = None
        raw_value = args.get("data", NOT_SET) if self.raw else NOT_SET
        has_json = False
        json_body: Any = None
        if raw_value is not NOT_SET:
            if body:
                raise TypeError(f"{self.operation_id}: pass either data=... or individual "
                                f"body fields, not both ({sorted(body)})")
            if self.raw == "application/json":
                has_json, json_body = True, raw_value
            else:
                data = raw_value.encode("utf-8") if isinstance(raw_value, str) else raw_value
                merged_headers.setdefault("Content-Type", self.raw)
        elif body:
            has_json, json_body = True, body
        elif self.body and self.method in ("POST", "PUT", "PATCH"):
            # e.g. PUT /user/starred/{owner}/{repo} – an empty body is still a body
            has_json, json_body = True, {}

        return PreparedCall(self.method, url, params, json_body, data,
                            merged_headers or None, self.upload, has_json)

    def __repr__(self) -> str:
        return f"<Endpoint {self.operation_id}: {self.method} {self.path}>"


def endpoint(method: str, path: str, operation_id: str, **meta: Any) -> Callable:
    """Decorator used by generated code to bind a method to a REST operation."""
    ep = Endpoint(method, path, operation_id, **meta)

    def decorate(fn: Callable) -> Callable:
        sig = inspect.signature(fn)

        def bind(self_: "Namespace", args: tuple, kwargs: dict) -> PreparedCall:
            bound = sig.bind(self_, *args, **kwargs)
            arguments = dict(bound.arguments)
            arguments.pop("self", None)
            headers = arguments.pop("headers", None)
            extra = arguments.pop("extra", None)
            return ep.prepare(arguments, extra, headers)

        @functools.wraps(fn)
        def wrapper(self_: "Namespace", *args: Any, **kwargs: Any) -> Any:
            prepared = bind(self_, args, kwargs)
            return self_._client._send(prepared).data

        def prepare(self_: "Namespace", *args: Any, **kwargs: Any) -> PreparedCall:
            return bind(self_, args, kwargs)

        wrapper.endpoint = ep  # type: ignore[attr-defined]
        wrapper.prepare = prepare  # type: ignore[attr-defined]
        return wrapper

    return decorate


class Namespace:
    """A group of related operations, e.g. ``gh.repos`` or ``gh.actions``."""

    #: Category name as used in GitHub's docs (``code-scanning``, ``repos``...).
    category = ""

    def __init__(self, client: "OctoPy"):
        self._client = client

    def operations(self) -> Dict[str, Endpoint]:
        """Map of method name -> :class:`Endpoint` for every operation here."""
        out = {}
        for name in dir(type(self)):
            attr = getattr(type(self), name)
            ep = getattr(attr, "endpoint", None)
            if isinstance(ep, Endpoint):
                out[name] = ep
        return out

    def __repr__(self) -> str:
        return f"<{type(self).__name__}: {len(self.operations())} operations>"
