"""The 0.1 convenience methods keep their signatures but now call the right endpoints."""
import json

import pytest
import responses

from octopy import ConfigurationError, EndpointRetiredError, OctoPy

API = "https://api.github.com"


@pytest.fixture
def gh():
    return OctoPy("tok", "acme", "acme-ent", repo="api")  # 0.1-style positional args


def body(i=0):
    return json.loads(responses.calls[i].request.body)


# --- Copilot -----------------------------------------------------------------------------
@responses.activate
def test_copilot_seat_management_uses_billing_endpoints(gh):
    responses.get(f"{API}/orgs/acme/copilot/billing/seats", json={"total_seats": 0, "seats": []})
    responses.get(f"{API}/orgs/acme/members/mona/copilot", json={"assignee": {"login": "mona"}})
    responses.post(f"{API}/orgs/acme/copilot/billing/selected_users", status=201,
                   json={"seats_created": 2})
    responses.delete(f"{API}/orgs/acme/copilot/billing/selected_users",
                     json={"seats_cancelled": 2})
    responses.post(f"{API}/orgs/acme/copilot/billing/selected_teams", status=201,
                   json={"seats_created": 5})
    responses.delete(f"{API}/orgs/acme/copilot/billing/selected_teams",
                     json={"seats_cancelled": 5})

    assert gh.list_copilot_seats_org(per_page=50, page=2)["seats"] == []
    assert "per_page=50" in responses.calls[0].request.url
    assert gh.get_copilot_seat_user("mona")["assignee"]["login"] == "mona"
    assert gh.add_users_to_copilot(["a", "b"]) == {"seats_created": 2}
    assert body(2) == {"selected_usernames": ["a", "b"]}
    assert gh.remove_users_from_copilot(["a", "b"]) == {"seats_cancelled": 2}
    assert body(3) == {"selected_usernames": ["a", "b"]}
    gh.add_teams_to_copilot(["t1"])
    assert body(4) == {"selected_teams": ["t1"]}
    gh.remove_teams_from_copilot(["t1"])
    assert body(5) == {"selected_teams": ["t1"]}


@pytest.mark.parametrize("name,args", [
    ("get_copilot_metrics_enterprise", ()), ("get_copilot_metrics_org", ()),
    ("get_copilot_metrics_team", ("t",)), ("get_copilot_usage_enterprise", ()),
    ("get_copilot_usage_org", ()), ("get_copilot_usage_team", ("t",)),
])
def test_retired_copilot_metrics_fail_clearly(gh, name, args):
    with pytest.raises(EndpointRetiredError, match="get_copilot_usage_report"):
        getattr(gh, name)(*args)


@responses.activate
def test_copilot_usage_report_downloads_and_parses(gh):
    link = "https://copilot-reports.example.net/org-28d.ndjson?sig=abc"
    responses.get(f"{API}/orgs/acme/copilot/metrics/reports/organization-28-day/latest",
                  json={"download_links": [link], "report_start_day": "2026-11-13",
                        "report_end_day": "2026-12-10"})
    responses.get(link, body='{"day":"2026-12-09","active_users":4}\n'
                             '{"day":"2026-12-10","active_users":5}\n',
                  content_type="application/octet-stream")
    records = gh.get_copilot_usage_report()
    assert [r["active_users"] for r in records] == [4, 5]
    assert "Authorization" not in responses.calls[1].request.headers

    responses.get(f"{API}/enterprises/acme-ent/copilot/metrics/reports/enterprise-1-day",
                  json={"download_links": [], "report_day": "2026-12-01"})
    meta = gh.get_copilot_usage_report(scope="enterprise", day="2026-12-01", download=False)
    assert meta["download_links"] == []
    assert responses.calls[2].request.url.endswith("enterprise-1-day?day=2026-12-01")


# --- Rulesets ----------------------------------------------------------------------------
@responses.activate
def test_org_rulesets(gh):
    nxt = f"{API}/orgs/acme/rulesets?per_page=100&page=2"
    responses.get(f"{API}/orgs/acme/rulesets", json=[{"id": 1}],
                  headers={"Link": f'<{nxt}>; rel="next"'})
    responses.get(nxt, json=[{"id": 2}])
    assert [r["id"] for r in gh.list_org_rulesets()] == [1, 2]  # every page now

    responses.post(f"{API}/orgs/acme/rulesets", status=201, json={"id": 3})
    gh.create_org_ruleset({"name": "main", "target": "branch", "enforcement": "active"})
    assert body(2) == {"name": "main", "target": "branch", "enforcement": "active"}

    responses.put(f"{API}/orgs/acme/rulesets/3", json={"id": 3})
    gh.update_org_ruleset(3, {"enforcement": "evaluate"})
    assert body(3) == {"enforcement": "evaluate"}

    responses.delete(f"{API}/orgs/acme/rulesets/3", status=204)
    assert gh.delete_org_ruleset(3) is None  # 0.1 crashed here: 204 has no JSON body


@responses.activate
def test_repo_rulesets_use_default_or_explicit_repo(gh):
    responses.get(f"{API}/repos/acme/api/rulesets", json=[])
    responses.get(f"{API}/repos/acme/web/rulesets/4", json={"id": 4})
    responses.delete(f"{API}/repos/acme/api/rulesets/4", status=204)
    assert gh.list_repo_rulesets() == []
    assert gh.get_repo_ruleset(4, repo="web") == {"id": 4}
    assert gh.delete_repo_ruleset(4) is None


def test_repo_methods_explain_missing_repo():
    with pytest.raises(ConfigurationError, match="repo"):
        OctoPy("tok", "acme").list_repo_rulesets()


# --- Custom properties -------------------------------------------------------------------
@responses.activate
def test_org_custom_property_definitions(gh):
    schema = f"{API}/orgs/acme/properties/schema"
    responses.get(schema, json=[{"property_name": "team"}])
    responses.get(f"{schema}/team", json={"property_name": "team", "value_type": "string",
                                          "required": False, "description": "Owner"})
    responses.put(f"{schema}/team", json={"property_name": "team"})
    responses.delete(f"{schema}/team", status=204)

    assert gh.list_org_custom_properties() == [{"property_name": "team"}]
    gh.create_org_custom_property("team", {"value_type": "string", "required": True})
    assert body(1) == {"value_type": "string", "required": True}
    gh.update_org_custom_property("team", {"required": True})  # merges with current definition
    assert body(3) == {"value_type": "string", "required": True, "description": "Owner"}
    assert gh.delete_org_custom_property("team") is None


@responses.activate
def test_repo_custom_property_values(gh):
    values = f"{API}/repos/acme/api/properties/values"
    responses.get(values, json=[{"property_name": "team", "value": "core"}])
    responses.patch(values, status=204)
    assert gh.get_repo_custom_property("team") == {"property_name": "team", "value": "core"}
    assert gh.get_repo_custom_property("missing") is None
    gh.create_repo_custom_property("team", {"value": "platform"})
    assert body(2) == {"properties": [{"property_name": "team", "value": "platform"}]}
    gh.delete_repo_custom_property("team")
    assert body(3) == {"properties": [{"property_name": "team", "value": None}]}


# --- Search & compare --------------------------------------------------------------------
@responses.activate
def test_search_hits_search_endpoints(gh):
    for kind in ("repositories", "code", "issues", "commits", "users", "topics", "labels"):
        responses.get(f"{API}/search/{kind}", json={"total_count": 0, "items": []})
    gh.search_repositories("octopy")
    gh.search_code("repo:acme/api TODO")
    gh.search_issues("is:issue is:open")
    gh.search_commits("fix")
    gh.search_users("mona")
    gh.search_topics("python")
    gh.search_labels(123, "bug")
    paths = [c.request.path_url.split("?")[0] for c in responses.calls]
    assert paths == ["/search/repositories", "/search/code", "/search/issues", "/search/commits",
                     "/search/users", "/search/topics", "/search/labels"]
    assert "sort=stars" in responses.calls[0].request.url


@responses.activate
def test_compare_commits(gh):
    responses.get(f"{API}/repos/acme/api/compare/abc...def", json={"status": "ahead"})
    assert gh.compare_commits("api", "abc", "def") == {"status": "ahead"}
