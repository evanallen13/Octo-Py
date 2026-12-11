"""Transport behaviour: auth headers, decoding, errors, rate limits, pagination, GraphQL."""
import json

import pytest
import requests
import responses

from octopy import (GraphQLError, NotFoundError, OctoPy, RateLimitError, ValidationError)

API = "https://api.github.com"


@pytest.fixture
def gh():
    client = OctoPy(token="t0k", org="acme")
    client._requester._sleep = lambda s: None  # never really sleep in tests
    return client


@responses.activate
def test_default_headers_and_auth(gh):
    responses.get(f"{API}/repos/o/r", json={"id": 1})
    assert gh.repos.get("o", "r") == {"id": 1}
    sent = responses.calls[0].request.headers
    assert sent["Authorization"] == "Bearer t0k"
    assert sent["Accept"] == "application/vnd.github+json"
    assert sent["X-GitHub-Api-Version"] == "2026-03-10"
    assert sent["User-Agent"].startswith("octopy/")


@responses.activate
def test_query_booleans_are_lowercase(gh):
    responses.get(f"{API}/orgs/acme/rulesets", json=[])
    gh.repos.get_org_rulesets("acme", per_page=5)
    responses.get(f"{API}/repos/o/r/rulesets", json=[])
    gh.repos.get_repo_rulesets("o", "r", includes_parents=False)
    assert responses.calls[1].request.url.endswith("includes_parents=false")


@responses.activate
def test_204_returns_none(gh):
    responses.delete(f"{API}/orgs/acme/rulesets/5", status=204)
    assert gh.repos.delete_org_ruleset("acme", 5) is None


@responses.activate
def test_text_and_binary_responses(gh):
    responses.get(f"{API}/repos/o/r/commits/abc", body="diff --git a b",
                  content_type="application/vnd.github.diff; charset=utf-8")
    assert gh.repos.get_commit("o", "r", "abc",
                               headers={"Accept": "application/vnd.github.diff"}) == "diff --git a b"
    responses.get(f"{API}/repos/o/r/zipball/main", body=b"PK\x03\x04",
                  content_type="application/zip")
    assert gh.repos.download_zipball_archive("o", "r", "main") == b"PK\x03\x04"


@responses.activate
def test_raw_file_contents_stay_text_even_for_json_files(gh):
    # Content-Type GitHub actually returns for Accept: application/vnd.github.raw+json
    responses.get(f"{API}/repos/o/r/contents/package.json", body='{"name": "app"}',
                  content_type="application/vnd.github.raw+json; charset=utf-8")
    raw = gh.repos.get_content("o", "r", "package.json",
                               headers={"Accept": "application/vnd.github.raw+json"})
    assert raw == '{"name": "app"}'


@responses.activate
def test_errors_are_typed_and_still_http_errors(gh):
    responses.get(f"{API}/repos/o/missing", status=404,
                  json={"message": "Not Found", "documentation_url": "https://docs"})
    with pytest.raises(NotFoundError) as info:
        gh.repos.get("o", "missing")
    assert isinstance(info.value, requests.HTTPError)
    assert info.value.status == 404 and info.value.message == "Not Found"
    responses.post(f"{API}/orgs/acme/repos", status=422,
                   json={"message": "Validation Failed", "errors": [{"code": "already_exists"}]})
    with pytest.raises(ValidationError) as info:
        gh.repos.create_in_org("acme", name="dup")
    assert info.value.errors == [{"code": "already_exists"}]


@responses.activate
def test_primary_rate_limit_waits_then_retries(gh):
    slept = []
    gh._requester._sleep = slept.append
    responses.get(f"{API}/user", status=403, json={"message": "API rate limit exceeded"},
                  headers={"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "0"})
    responses.get(f"{API}/user", json={"login": "me"})
    assert gh.users.get_authenticated() == {"login": "me"}
    assert len(slept) == 1


@responses.activate
def test_secondary_rate_limit_honours_retry_after(gh):
    slept = []
    gh._requester._sleep = slept.append
    responses.post(f"{API}/repos/o/r/issues", status=429, headers={"Retry-After": "7"},
                   json={"message": "You have exceeded a secondary rate limit"})
    responses.post(f"{API}/repos/o/r/issues", status=201, json={"number": 1})
    assert gh.issues.create("o", "r", title="hi") == {"number": 1}
    assert slept == [7.0]


@responses.activate
def test_rate_limit_raises_when_waiting_is_disabled():
    gh = OctoPy(token="t", wait_on_rate_limit=False)
    responses.get(f"{API}/user", status=403, json={"message": "API rate limit exceeded"},
                  headers={"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "1999999999"})
    with pytest.raises(RateLimitError) as info:
        gh.users.get_authenticated()
    assert info.value.reset_at == 1999999999


@responses.activate
def test_plain_403_is_not_treated_as_rate_limit(gh):
    responses.get(f"{API}/orgs/acme/copilot/billing/seats", status=403,
                  json={"message": "Resource not accessible by integration"},
                  headers={"X-RateLimit-Remaining": "4000"})
    with pytest.raises(Exception) as info:
        gh.copilot.list_copilot_seats("acme")
    assert type(info.value).__name__ == "ForbiddenError"


@responses.activate
def test_paginate_follows_link_headers_and_unwraps(gh):
    first = f"{API}/repos/o/r/actions/runs?per_page=100"
    second = f"{API}/repositories/1/actions/runs?per_page=100&page=2"
    responses.get(first, json={"total_count": 3, "workflow_runs": [{"id": 1}, {"id": 2}]},
                  headers={"Link": f'<{second}>; rel="next", <{second}>; rel="last"'},
                  match=[responses.matchers.query_param_matcher({"per_page": "100"})])
    responses.get(second, json={"total_count": 3, "workflow_runs": [{"id": 3}]},
                  match=[responses.matchers.query_param_matcher({"per_page": "100", "page": "2"})])
    runs = list(gh.paginate(gh.actions.list_workflow_runs_for_repo, "o", "r"))
    assert [r["id"] for r in runs] == [1, 2, 3]


@responses.activate
def test_paginate_route_string_and_max_pages(gh):
    nxt = f"{API}/orgs/acme/members?per_page=100&page=2"
    responses.get(f"{API}/orgs/acme/members", json=[{"login": "a"}],
                  headers={"Link": f'<{nxt}>; rel="next"'})
    assert list(gh.paginate("GET /orgs/{org}/members", org="acme", max_pages=1)) == [{"login": "a"}]
    assert len(responses.calls) == 1


@responses.activate
def test_request_escape_hatch(gh):
    responses.post(f"{API}/repos/o/r/labels", status=201, json={"name": "bug"})
    resp = gh.request("POST /repos/{owner}/{repo}/labels", owner="o", repo="r", name="bug")
    assert resp.status_code == 201 and resp.data == {"name": "bug"}
    assert json.loads(responses.calls[0].request.body) == {"name": "bug"}


@responses.activate
def test_credentials_never_leave_github_hosts(gh):
    responses.get("https://example-storage.blob.core.windows.net/report.ndjson?sig=x",
                  body='{"day":"2026-12-01"}\n', content_type="application/x-ndjson")
    gh.download("https://example-storage.blob.core.windows.net/report.ndjson?sig=x")
    assert "Authorization" not in responses.calls[0].request.headers


@responses.activate
def test_release_asset_upload_goes_to_uploads_host(gh):
    responses.post("https://uploads.github.com/repos/o/r/releases/9/assets", status=201,
                   json={"id": 1})
    gh.repos.upload_release_asset("o", "r", 9, name="app.zip", data=b"bytes",
                                  headers={"Content-Type": "application/zip"})
    req = responses.calls[0].request
    assert req.headers["Content-Type"] == "application/zip"
    assert req.headers["Authorization"] == "Bearer t0k"
    assert "name=app.zip" in req.url


@pytest.mark.parametrize("base,graphql,uploads,version", [
    ("https://api.github.com", "https://api.github.com/graphql", "https://uploads.github.com",
     "2026-03-10"),
    ("https://api.octocorp.ghe.com", "https://api.octocorp.ghe.com/graphql",
     "https://uploads.octocorp.ghe.com", "2026-03-10"),
    ("https://ghes.example.com/api/v3", "https://ghes.example.com/api/graphql",
     "https://ghes.example.com/api/uploads", "2022-11-28"),
])
def test_enterprise_hosts(base, graphql, uploads, version):
    gh = OctoPy(token="t", base_url=base)
    assert gh._requester.graphql_url == graphql
    assert gh._requester.uploads_url == uploads
    assert gh.api_version == version


@responses.activate
def test_raw_markdown_body(gh):
    responses.post(f"{API}/markdown/raw", body="<p>hi</p>", content_type="text/html")
    assert gh.markdown.render_raw(data="hi") == "<p>hi</p>"
    assert responses.calls[0].request.headers["Content-Type"] == "text/plain"


@responses.activate
def test_graphql_and_errors(gh):
    responses.post(f"{API}/graphql", json={"data": {"viewer": {"login": "me"}}})
    assert gh.graphql("query { viewer { login } }") == {"viewer": {"login": "me"}}
    responses.post(f"{API}/graphql", json={"data": None, "errors": [{"message": "boom"}]})
    with pytest.raises(GraphQLError, match="boom"):
        gh.graphql("query { nope }")


@responses.activate
def test_graphql_paginate(gh):
    page1 = {"data": {"organization": {"repositories": {
        "nodes": [{"name": "a"}], "pageInfo": {"hasNextPage": True, "endCursor": "C1"}}}}}
    page2 = {"data": {"organization": {"repositories": {
        "nodes": [{"name": "b"}], "pageInfo": {"hasNextPage": False, "endCursor": "C2"}}}}}
    responses.post(f"{API}/graphql", json=page1)
    responses.post(f"{API}/graphql", json=page2)
    query = ("query($org: String!, $cursor: String) { organization(login: $org) { "
             "repositories(first: 100, after: $cursor) { nodes { name } "
             "pageInfo { hasNextPage endCursor } } } }")
    names = [n["name"] for n in gh.graphql_paginate(query, {"org": "acme"})]
    assert names == ["a", "b"]
    assert json.loads(responses.calls[1].request.body)["variables"] == {"org": "acme",
                                                                        "cursor": "C1"}
