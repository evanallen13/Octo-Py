"""Every generated operation can be called and builds the request GitHub expects."""
import inspect
import json
import os
import re
from pathlib import Path

import pytest

from octopy import OPERATION_COUNT, OctoPy
from octopy.rest import NAMESPACES, OPERATIONS
from octopy.rest._base import Endpoint

gh = OctoPy(token="test-token", org="acme")


def dummy(annotation: str, name: str):
    ann = annotation.replace("Optional[", "")
    literal = re.match(r"Literal\[(.+?)[,\]]", ann)
    if literal:
        return eval(literal.group(1))  # noqa: S307 - first literal value from generated code
    if ann.startswith("int"):
        return 7
    if ann.startswith("bool"):
        return True
    if ann.startswith("float"):
        return 1.5
    if ann.startswith("List"):
        return ["x"]
    if ann.startswith("Dict"):
        return {"k": "v"}
    return f"v-{name}"


def all_methods():
    for op_id, (attr, name) in sorted(OPERATIONS.items()):
        yield pytest.param(op_id, attr, name, id=op_id)


def test_operation_count_matches_index():
    assert len(OPERATIONS) == OPERATION_COUNT
    assert OPERATION_COUNT > 1500
    total = sum(len(getattr(gh, attr).operations()) for attr in NAMESPACES)
    assert total == OPERATION_COUNT


def test_namespaces_are_not_shadowed_by_client_methods():
    for attr in NAMESPACES:
        assert isinstance(inspect.getattr_static(OctoPy, attr), property), attr


@pytest.mark.parametrize("op_id,attr,name", list(all_methods()))
def test_every_operation_builds_its_request(op_id, attr, name):
    namespace = getattr(gh, attr)
    method = getattr(namespace, name)
    ep: Endpoint = method.endpoint
    assert ep.operation_id == op_id
    sig = inspect.signature(method)

    args, kwargs, expected_url = [], {}, ep.path
    for pname, param in sig.parameters.items():
        if param.kind in (param.VAR_KEYWORD,) or pname == "headers":
            continue
        required = param.default is inspect.Parameter.empty
        if not required:
            continue
        value = dummy(str(param.annotation), pname)
        if param.kind == param.POSITIONAL_OR_KEYWORD:
            args.append(value)
            api = ep.api_name(pname)
            expected_url = expected_url.replace("{" + api + "}", str(value))
        else:
            kwargs[pname] = value

    prepared = method.__func__.prepare(namespace, *args, **kwargs)
    assert prepared.method == ep.method
    assert prepared.url == expected_url
    assert "{" not in prepared.url
    assert prepared.upload == ep.upload

    for pname, value in kwargs.items():
        api = ep.api_name(pname)
        if pname in ep.query:
            assert prepared.params[api] == value
        elif pname in ep.body:
            assert prepared.json[api] == value
        elif pname == "data":
            sent = prepared.json if prepared.has_json else prepared.data
            assert sent is not None


def test_path_params_are_url_encoded_but_keep_slashes():
    prepared = gh.repos.get_content.prepare(gh.repos, "o", "r", "docs/a b#c.md")
    assert prepared.url == "/repos/o/r/contents/docs/a%20b%23c.md"


def test_not_set_omits_but_none_sends_null():
    prepared = gh.issues.update.prepare(gh.issues, "o", "r", 1, title="t", milestone=None)
    assert prepared.json == {"title": "t", "milestone": None}
    assert "body" not in prepared.json


def test_extra_kwargs_go_to_query_for_get_and_body_for_post():
    get = gh.repos.list_for_org.prepare(gh.repos, "acme", future_param="x")
    assert get.params["future_param"] == "x"
    post = gh.repos.create_in_org.prepare(gh.repos, "acme", name="n", future_field=1)
    assert post.json == {"name": "n", "future_field": 1}


def test_renamed_parameters_map_back_to_api_names():
    prepared = gh.actions.update_org_variable.prepare(gh.actions, "acme", "VAR", body_name="NEW")
    assert prepared.url == "/orgs/acme/actions/variables/VAR"
    assert prepared.json == {"name": "NEW"}


def test_raw_body_and_flattened_fields_are_mutually_exclusive():
    with pytest.raises(TypeError):
        gh.issues.add_labels.prepare(gh.issues, "o", "r", 1, labels=["a"], data=["b"])
    raw = gh.issues.add_labels.prepare(gh.issues, "o", "r", 1, data=["bug"])
    assert raw.json == ["bug"]


def test_missing_required_argument_is_a_type_error():
    with pytest.raises(TypeError):
        gh.repos.create_in_org("acme")  # name is required


@pytest.mark.skipif(not os.getenv("OCTOPY_SPEC_DIR"), reason="set OCTOPY_SPEC_DIR to cross-check")
def test_generated_routes_match_the_openapi_description():
    base = Path(os.environ["OCTOPY_SPEC_DIR"])
    from octopy.rest._meta import API_VERSION
    routes = {}
    for rel in (f"ghec/ghec.{API_VERSION}.json", f"api.github.com/api.github.com.{API_VERSION}.json"):
        doc = json.loads((base / rel).read_text())
        for path, item in doc["paths"].items():
            for method, op in item.items():
                if isinstance(op, dict) and "operationId" in op:
                    routes.setdefault(op["operationId"], (method.upper(), path))
    assert set(routes) == set(OPERATIONS)
    for op_id, (attr, name) in OPERATIONS.items():
        ep = getattr(getattr(gh, attr), name).endpoint
        assert (ep.method, ep.path) == routes[op_id], op_id
