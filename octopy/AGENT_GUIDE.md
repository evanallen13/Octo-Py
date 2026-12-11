# OctoPy – guide for AI coding agents

Read this before writing Python that calls GitHub with OctoPy. It is short on purpose:
follow the rules, use the lookup commands, and don't guess method names.

- Import name: `octopy`. Distribution name: `Evan-Octo-Py`. Not on PyPI.
- Covers every GitHub REST operation (github.com, GHE.com, GitHub Enterprise Server) plus GraphQL.
- Print this guide any time: `python -m octopy guide`

## Install

```bash
pip install "git+https://github.com/evanallen13/Octo-Py@v0.2.0"
```

In `requirements.txt` / `pyproject.toml` dependencies:

```text
Evan-Octo-Py @ git+https://github.com/evanallen13/Octo-Py@v0.2.0
Evan-Octo-Py[app] @ git+https://github.com/evanallen13/Octo-Py@v0.2.0   # if using GitHub App auth
```

Python 3.10+. Releases: https://github.com/evanallen13/Octo-Py/releases

## Find the method – don't guess

Method names come from GitHub's operationIds and are often not what you'd guess
(org rulesets are `gh.repos.get_org_rulesets`; Copilot seats are
`gh.copilot.list_copilot_seats`). Look them up:

```bash
python -m octopy find GET /orgs/{org}/repos          # by route (placeholders or real values)
python -m octopy find /repos/octocat/hello/pulls/7    # real paths work too
python -m octopy find create issue comment            # by words in the name/summary
python -m octopy find copilot seats --json            # machine-readable
python -m octopy show pulls.merge                     # full signature + parameter docs
```

From Python: `octopy.find_operations("GET /orgs/{org}/repos")` and `octopy.describe("pulls.merge")`.
The full table is `docs/ENDPOINTS.md` in the repository.

## Rules

1. **Create one client and reuse it.** `gh = OctoPy(token=...)` or `gh = OctoPy.from_env()`
   (reads `GITHUB_TOKEN`/`GH_TOKEN`, `GITHUB_ORG`, `GITHUB_ENTERPRISE`, `GITHUB_REPO`,
   `GITHUB_API_URL`). Never hard-code tokens.
2. **Call generated methods:** `gh.<namespace>.<method>(...)`. Don't build URLs or use
   `requests` directly.
3. **Path parameters are positional and in route order; everything else is keyword-only.**
   `gh.pulls.merge("owner", "repo", 42, merge_method="squash")`.
4. **List methods return one page.** To get everything, use
   `gh.paginate(gh.<ns>.<method>, *path_args, **filters)`. It follows `Link` headers, sets
   `per_page=100`, and unwraps responses like `{"total_count": 3, "workflow_runs": [...]}`.
   `python -m octopy find <query> --json` marks list endpoints with `"paginated": true`.
5. **Omit optional fields you don't want to send.** Passing `None` sends JSON `null`, which
   clears the value on GitHub (e.g. `milestone=None` removes the milestone).
6. **Return values:** parsed JSON (`dict`/`list`); `None` for `204 No Content` (most deletes,
   many PUTs); `str` for text media types (diffs, raw file contents); `bytes` for archives.
7. **Catch specific errors** from `octopy`: `NotFoundError` (404 – also returned when the token
   can't see the resource), `UnauthorizedError` (401), `ForbiddenError` (403),
   `ValidationError` (422, see `.errors`), `ConflictError` (409), `RateLimitError`,
   `ServerError` (5xx). All subclass `GitHubError` and `requests.HTTPError`.
   Useful attributes: `.status`, `.message`, `.errors`, `.documentation_url`, `.request_id`.
8. **Rate limits and transient failures are handled for you** (sleeps until reset /
   `Retry-After`, retries 5xx on idempotent calls). In latency-sensitive code pass
   `wait_on_rate_limit=False` and handle `RateLimitError`.
9. **Need something not in the generated methods** (brand-new field or endpoint)? Pass extra
   keyword arguments (they go to the query string for GET/DELETE, the JSON body otherwise),
   or call the route: `gh.request("GET /repos/{owner}/{repo}/topics", owner=o, repo=r).data`.

## Common tasks

```python
from octopy import OctoPy, NotFoundError

gh = OctoPy.from_env()

# Repositories
repo = gh.repos.get("my-org", "api")
repos = list(gh.paginate(gh.repos.list_for_org, "my-org", type="all"))
gh.repos.create_in_org("my-org", name="new-service", private=True)

# Files: raw contents as text, then update (content must be base64)
import base64
text = gh.repos.get_content("my-org", "api", "README.md",
                            headers={"Accept": "application/vnd.github.raw+json"})
meta = gh.repos.get_content("my-org", "api", "README.md")          # JSON with "sha"
gh.repos.create_or_update_file_contents(
    "my-org", "api", "README.md", message="docs: update readme",
    content=base64.b64encode(b"# API\n").decode(), sha=meta["sha"], branch="main")

# Issues and pull requests
issue = gh.issues.create("my-org", "api", title="Flaky test", labels=["ci"])
gh.issues.create_comment("my-org", "api", issue["number"], body="Investigating")
open_prs = list(gh.paginate(gh.pulls.list, "my-org", "api", state="open"))
pr = gh.pulls.create("my-org", "api", head="fix/flaky", base="main", title="Fix flaky test")
gh.pulls.merge("my-org", "api", pr["number"], merge_method="squash")

# Actions
gh.actions.create_workflow_dispatch("my-org", "api", "deploy.yml", ref="main",
                                    inputs={"environment": "prod"})
failed = gh.paginate(gh.actions.list_workflow_runs_for_repo, "my-org", "api", status="failure")

# Organization and teams
members = list(gh.paginate(gh.orgs.list_members, "my-org"))
gh.teams.add_or_update_membership_for_user_in_org("my-org", "platform", "mona", role="member")

# Search (results are under "items"; paginate unwraps them)
hits = list(gh.paginate(gh.search.code, q="org:my-org TODO language:python", max_pages=2))

# Releases (asset upload goes to the uploads host automatically)
rel = gh.repos.create_release("my-org", "api", tag_name="v1.2.0", generate_release_notes=True)
with open("dist/app.zip", "rb") as fh:
    gh.repos.upload_release_asset("my-org", "api", rel["id"], name="app.zip", data=fh.read(),
                                  headers={"Content-Type": "application/zip"})

# Existence checks: 404 means "no"
try:
    gh.repos.get("my-org", "maybe-missing")
except NotFoundError:
    ...
```

Actions secrets need the value encrypted with the repo public key
(`gh.actions.get_repo_public_key(owner, repo)`) using libsodium (`pynacl`) before calling
`gh.actions.create_or_update_repo_secret(owner, repo, name, encrypted_value=..., key_id=...)`.

## Authentication

```python
OctoPy(token="ghp_...")                                   # PAT / OAuth / GITHUB_TOKEN
OctoPy(app_id=123, org="my-org", key_path="app.pem")      # GitHub App installation (needs [app] extra)
OctoPy(app_id=123, org="my-org", private_key=pem_string)  # key from a secret store
gh.as_app()                                               # JWT auth for /app/* endpoints
gh.as_installation(org="other-org")                       # another installation of the same App
```

Installation tokens refresh automatically. For scoped tokens use
`octopy.AppInstallationAuth(..., repositories=[...], permissions={"contents": "read"})`
and pass it as `OctoPy(auth=...)`.

## Enterprise hosts and API versions

```python
OctoPy(token=t, base_url="https://api.SUBDOMAIN.ghe.com")       # GHE.com
OctoPy(token=t, base_url="https://HOST/api/v3")                 # GitHub Enterprise Server
```

OctoPy sends `X-GitHub-Api-Version: 2026-03-10` (`2022-11-28` for GHES URLs). Pin with
`OctoPy(api_version="2022-11-28")` if code relies on fields removed in 2026-03-10 (for example
the top-level `rate` object of `/rate_limit`; use `resources.core` instead).

## GraphQL

```python
gh.graphql("query($login: String!) { user(login: $login) { name } }", login="octocat")
for node in gh.graphql_paginate(
        "query($cursor: String) { organization(login: \"my-org\") { repositories(first: 100, "
        "after: $cursor) { nodes { name } pageInfo { hasNextPage endCursor } } } }"):
    ...
```

`graphql_paginate` needs a `$cursor` variable, `after: $cursor`, and `pageInfo { hasNextPage endCursor }`.
GraphQL errors raise `octopy.GraphQLError` (`.errors`, partial `.data`).

## Webhooks

```python
from octopy import parse_event
event = parse_event(request.headers, raw_body_bytes, secret=WEBHOOK_SECRET)  # raises ValueError if forged
event["event"], event["action"], event["payload"]
```

## Copilot

- Seats: `gh.copilot.list_copilot_seats(org)`, `gh.copilot.add_copilot_seats_for_users(org, selected_usernames=[...])`.
- Usage metrics: `gh.get_copilot_usage_report(scope="organization")` downloads and parses the
  latest 28-day report (or `day="YYYY-MM-DD"`). The legacy `get_copilot_metrics_*` /
  `get_copilot_usage_*` helpers raise `EndpointRetiredError` – GitHub shut those APIs down.

## Older convenience helpers

`OctoPy(token, org, enterprise, repo=...)` also exposes 0.1-era helpers such as
`gh.list_org_rulesets()`, `gh.add_users_to_copilot([...])`, `gh.search_repositories(q)`,
`gh.compare_commits(repo, base, head)`. They use the client's `org`/`repo`. Prefer the
namespaced methods in new code; use the helpers only when they match exactly.

## Testing code that uses OctoPy

Mock HTTP with the `responses` library against `https://api.github.com`:

```python
import responses
from octopy import OctoPy

@responses.activate
def test_lists_repos():
    responses.get("https://api.github.com/orgs/acme/repos", json=[{"name": "api"}])
    gh = OctoPy(token="test")
    assert [r["name"] for r in gh.paginate(gh.repos.list_for_org, "acme")] == ["api"]
```
