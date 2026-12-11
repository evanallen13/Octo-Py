"""Method lookup (find_operations / describe) and the ``python -m octopy`` CLI."""
import json

import pytest

from octopy import describe, find_operations
from octopy.__main__ import main, read_guide


@pytest.mark.parametrize("query,expected", [
    ("GET /orgs/{org}/repos", "gh.repos.list_for_org"),
    ("get /orgs/acme/repos", "gh.repos.list_for_org"),            # real values, any case
    ("PUT /repos/o/r/pulls/7/merge", "gh.pulls.merge"),
    ("repos/get", "gh.repos.get"),                                 # operationId
    ("gh.pulls.merge", "gh.pulls.merge"),                          # call path
    ("create issue comment", "gh.issues.create_comment"),          # words
])
def test_find_operations_best_match(query, expected):
    assert find_operations(query)[0]["call"] == expected


def test_exact_route_hides_partial_matches():
    calls = [r["call"] for r in find_operations("GET /orgs/{org}/repos")]
    assert calls == ["gh.repos.list_for_org"]


def test_find_reports_pagination_and_docs():
    hit = find_operations("GET /repos/{owner}/{repo}/pulls")[0]
    assert hit["paginated"] is True
    assert hit["docs_url"].startswith("https://docs.github.com/")
    assert hit["signature"].startswith("gh.pulls.list(owner, repo, *, ")


def test_find_no_match():
    assert find_operations("definitely nothing like this xyzzy") == []
    assert find_operations("   ") == []


def test_describe_accepts_several_spellings():
    for target in ("pulls.merge", "gh.pulls.merge()", "pulls/merge"):
        info = describe(target)
        assert info["http"] == "PUT /repos/{owner}/{repo}/pulls/{pull_number}/merge"
        assert "merge_method" in info["signature"]
    with pytest.raises(KeyError):
        describe("nope")


def test_guide_is_packaged_and_mentions_the_essentials():
    guide = read_guide()
    for must in ("python -m octopy find", "gh.paginate", "NotFoundError", "Evan-Octo-Py"):
        assert must in guide


def test_cli(capsys):
    assert main(["find", "GET", "/orgs/{org}/repos"]) == 0
    assert "gh.repos.list_for_org(org, *," in capsys.readouterr().out
    assert main(["find", "copilot", "seats", "--json", "-n", "2"]) == 0
    assert len(json.loads(capsys.readouterr().out)) == 2
    assert main(["show", "pulls.merge"]) == 0
    assert "Merge a pull request" in capsys.readouterr().out
    assert main(["find", "xyzzy-nothing"]) == 1
    assert main(["show", "nope.nothing"]) == 1
    assert main(["guide"]) == 0
    assert "guide for AI coding agents" in capsys.readouterr().out
