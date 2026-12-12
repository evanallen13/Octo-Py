"""The example skills' scripts run end-to-end against mocked GitHub."""
import importlib.util
import json
from pathlib import Path

import pytest
import responses

API = "https://api.github.com"
SKILLS = Path(__file__).resolve().parent.parent / "skills"


def load(rel):
    spec = importlib.util.spec_from_file_location(rel.replace("/", "_"), SKILLS / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(autouse=True)
def env(monkeypatch, tmp_path):
    monkeypatch.setenv("GITHUB_TOKEN", "t")
    monkeypatch.delenv("GITHUB_API_URL", raising=False)
    monkeypatch.chdir(tmp_path)


def test_every_skill_has_frontmatter_and_pins_a_release():
    for skill_md in SKILLS.glob("*/SKILL.md"):
        text = skill_md.read_text()
        assert text.startswith("---\nname: " + skill_md.parent.name + "\n"), skill_md
        assert "description:" in text.split("---")[1]
        assert "Octo-Py@v" in text


@responses.activate
def test_org_audit(capsys):
    responses.get(f"{API}/orgs/acme/repos", json=[
        {"name": "api", "visibility": "private", "archived": False, "fork": False,
         "default_branch": "main", "pushed_at": "2020-01-01T00:00:00Z", "language": "Python",
         "open_issues_count": 2},
        {"name": "old", "visibility": "public", "archived": True, "fork": False,
         "default_branch": "main", "pushed_at": None, "language": None, "open_issues_count": 0}])
    responses.get(f"{API}/repos/acme/api/rulesets", json=[{"name": "protect"}])
    assert load("github-org-audit/scripts/org_audit.py").main(["acme", "--rulesets"]) == 0
    out = capsys.readouterr().out
    assert "1 repos" in out and "stale (>12 months): 1" in out and "no ruleset: 0" in out
    assert "protect" in Path("repos.csv").read_text()


@responses.activate
def test_copilot_seat_report(capsys):
    responses.get(f"{API}/orgs/acme/copilot/billing/seats", json={"total_seats": 2, "seats": [
        {"assignee": {"login": "mona"}, "last_activity_at": "2099-01-01T00:00:00Z",
         "created_at": "2025-01-01T00:00:00Z"},
        {"assignee": {"login": "hubot"}, "last_activity_at": None,
         "created_at": "2025-01-01T00:00:00Z", "pending_cancellation_date": "2027-01-01"}]})
    assert load("copilot-seat-report/scripts/seat_report.py").main(["acme"]) == 0
    out = capsys.readouterr().out
    assert "2 seats" in out and "'never used': 1" in out and "pending cancellation: 1" in out
    assert "hubot" in out


@responses.activate
def test_actions_failure_triage(capsys):
    responses.get(f"{API}/repos/o/r/actions/runs", json={"total_count": 1, "workflow_runs": [
        {"id": 9, "name": "CI", "head_branch": "main", "html_url": "https://x/runs/9",
         "created_at": "2026-12-10T00:00:00Z"}]})
    responses.get(f"{API}/repos/o/r/actions/runs/9/jobs", json={"total_count": 1, "jobs": [
        {"id": 1, "name": "test", "conclusion": "failure",
         "steps": [{"name": "Install", "conclusion": "success"},
                   {"name": "pytest", "conclusion": "failure"}]}]})
    assert load("actions-failure-triage/scripts/triage.py").main(["o", "r", "--branch", "main"]) == 0
    out = capsys.readouterr().out
    assert "CI: 1 failures" in out and "1x test / pytest" in out
    assert "status=failure" in responses.calls[0].request.url


@responses.activate
def test_ruleset_rollout_dry_run_then_apply(capsys):
    example = str(SKILLS / "org-ruleset-rollout/examples/protect-default-branch.json")
    mod = load("org-ruleset-rollout/scripts/rollout.py")
    responses.get(f"{API}/orgs/acme/rulesets", json=[{"id": 5, "name": "protect-default-branch"}])
    assert mod.main(["acme", example]) == 0
    assert "Plan: update" in capsys.readouterr().out
    assert len(responses.calls) == 1  # dry run changed nothing

    responses.put(f"{API}/orgs/acme/rulesets/5", json={"id": 5})
    assert mod.main(["acme", example, "--apply"]) == 0
    sent = json.loads(responses.calls[-1].request.body)
    assert sent["name"] == "protect-default-branch" and sent["enforcement"] == "evaluate"
