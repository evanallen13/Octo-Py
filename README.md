# OctoPy

A Python client for **the entire GitHub REST API** – all 1,608 operations GitHub documents for
github.com, GitHub Enterprise Cloud (incl. GHE.com) and GitHub Enterprise Server – plus GraphQL,
GitHub App auth, pagination, rate-limit handling and webhook verification.

## How to use

### 1. Install

```bash
pip install "git+https://github.com/evanallen13/Octo-Py@v0.2.0"
```

Needs Python 3.10+. For the release wheel, GitHub App support or a `requirements.txt` line, see
[Install options](#install-options).

### 2. Create a client

```python
from octopy import OctoPy

gh = OctoPy(token="ghp_...")   # a personal access token, OAuth token or GITHUB_TOKEN
gh = OctoPy.from_env()         # or read GITHUB_TOKEN, GITHUB_ORG and GITHUB_API_URL from the environment
```

Using a GitHub App, GHE.com or GitHub Enterprise Server? See [Authentication](#authentication) and
[GitHub Enterprise](#github-enterprise).

### 3. Call any endpoint

Every REST endpoint is a method: `gh.<namespace>.<method>(...)`. Path parameters (owner, repo,
numbers) go first in order; everything else is a keyword argument. You get back parsed JSON
(a `dict` or `list`).

```python
repo = gh.repos.get("octocat", "hello-world")
print(repo["stargazers_count"])

gh.issues.create("my-org", "api", title="Flaky test", labels=["ci"])
gh.pulls.merge("my-org", "api", 42, merge_method="squash")
gh.actions.create_workflow_dispatch("my-org", "api", "deploy.yml", ref="main",
                                    inputs={"environment": "prod"})
```

### 4. Find the method for a GitHub endpoint

Search **[docs/ENDPOINTS.md](docs/ENDPOINTS.md)** for the route or the title of the GitHub docs
page – e.g. `GET /orgs/{org}/repos` → `gh.repos.list_for_org()`. In Python:

```python
help(gh.repos.list_for_org)                                # parameters, route and docs link
gh.operation("repos/list-for-org")                         # by GitHub's operationId
gh.request("GET /orgs/{org}/repos", org="my-org").data     # or call the route directly
```

### 5. Get every page of a list

```python
for repo in gh.paginate(gh.repos.list_for_org, "my-org"):
    print(repo["full_name"])
```

### 6. Handle errors

```python
from octopy import NotFoundError

try:
    gh.repos.get("my-org", "does-not-exist")
except NotFoundError as err:
    print(err.status, err.message)
```

Runnable tour: [examples/quickstart.py](examples/quickstart.py). The sections below cover each
feature in detail.

### Using OctoPy with AI coding agents

Point your agent at **[octopy/AGENT_GUIDE.md](octopy/AGENT_GUIDE.md)** – a compact guide with
rules, return types, errors and common tasks. It ships inside the package, so an agent in any
project can read it with `python -m octopy guide`, and look up methods instead of guessing:

```bash
python -m octopy find GET /orgs/{org}/repos     # -> gh.repos.list_for_org(org, *, type=..., ...)
python -m octopy find create issue comment
python -m octopy show pulls.merge               # full signature and parameter docs
```

[`skills/`](skills/) has ready-made agent skills (org audit, Copilot seats, Actions triage,
ruleset rollout). [`llms.txt`](llms.txt) indexes the docs for LLM tools, and [AGENTS.md](AGENTS.md) tells agents
how to work on this repo.

## Install options

OctoPy is published as [GitHub Releases](https://github.com/evanallen13/Octo-Py/releases), not on
PyPI. Install a release's wheel, or straight from a tag:

```bash
pip install "https://github.com/evanallen13/Octo-Py/releases/download/v0.2.0/evan_octo_py-0.2.0-py3-none-any.whl"
pip install "git+https://github.com/evanallen13/Octo-Py@v0.2.0"
```

With GitHub App support (adds PyJWT), or pinned in a `requirements.txt`:

```bash
pip install "Evan-Octo-Py[app] @ git+https://github.com/evanallen13/Octo-Py@v0.2.0"
```

```text
Evan-Octo-Py[app] @ https://github.com/evanallen13/Octo-Py/releases/download/v0.2.0/evan_octo_py-0.2.0-py3-none-any.whl
```

Release files carry a signed build attestation; check one with
`gh attestation verify evan_octo_py-0.2.0-py3-none-any.whl --repo evanallen13/Octo-Py`.

The only runtime dependency is `requests`.

## How the API is organised

Methods mirror GitHub's own docs and Octokit: the `operationId` `repos/list-for-org` becomes
`gh.repos.list_for_org(...)`. There are 55 namespaces – `actions`, `apps`, `billing`, `checks`,
`code_scanning`, `copilot`, `dependabot`, `enterprise_admin`, `git`, `issues`, `orgs`,
`packages`, `pulls`, `repos`, `scim`, `search`, `secret_scanning`, `teams`, `users` and more.
**[docs/ENDPOINTS.md](docs/ENDPOINTS.md)** lists every method with its HTTP route and docs link.

* **Path parameters** are positional: `gh.pulls.get("owner", "repo", 42)`.
* **Query and body parameters** are keyword-only, typed, and documented in the docstring, so
  your editor autocompletes them.
* **Optional body fields** you leave out are not sent. Pass `None` to send JSON `null`
  (e.g. `gh.issues.update(o, r, 7, milestone=None)` clears a milestone).
* **Anything newer than the generated code** can be passed as an extra keyword
  (`gh.repos.update(o, r, some_new_field=True)`), or use the escape hatch:

```python
resp = gh.request("GET /repos/{owner}/{repo}/topics", owner="octocat", repo="hello-world")
resp.data, resp.status_code, resp.headers
```

* **Custom media types:** `gh.repos.get_commit(o, r, sha, headers={"Accept": "application/vnd.github.diff"})`
  returns the diff as text; archive downloads return `bytes`; `204 No Content` returns `None`.
* **Look up by operationId:** `gh.operation("repos/get")("octocat", "hello-world")`.

## Pagination

```python
repos = list(gh.paginate(gh.repos.list_for_org, "my-org"))           # every page
alerts = gh.paginate(gh.dependabot.list_alerts_for_org, "my-org", state="open")
members = gh.paginate("GET /orgs/{org}/members", org="my-org", max_pages=5)
for page in gh.iter_pages(gh.repos.list_for_org, "my-org"):           # raw pages + headers
    print(page.headers["X-RateLimit-Remaining"], len(page.data))
```

`paginate` follows `Link` headers, defaults `per_page` to 100, and unwraps responses like
`{"total_count": .., "workflow_runs": [...]}` so you always iterate the items.

## Authentication

```python
OctoPy(token="ghp_...")                                   # PAT, OAuth or GITHUB_TOKEN
OctoPy.from_env()                                         # GITHUB_TOKEN/GH_TOKEN, GITHUB_ORG, GITHUB_API_URL...

# GitHub App installation – tokens are minted and refreshed automatically
gh = OctoPy(app_id=123456, org="my-org", key_path="app_key.pem")
gh.as_app().apps.list_installations()                     # endpoints that need the App JWT
gh.as_installation(org="other-org")                       # another installation, same App
```

For finer control use the auth classes directly, e.g. a token scoped to two repos with read-only
contents:

```python
from octopy import AppInstallationAuth
auth = AppInstallationAuth(123456, key_path="app_key.pem", org="my-org",
                           repositories=["api", "web"], permissions={"contents": "read"})
gh = OctoPy(auth=auth)
```

Credentials are only ever sent to GitHub API hosts – never to the third-party storage that
report and artifact download links point at.

## GitHub Enterprise

```python
OctoPy(token=..., base_url="https://api.octocorp.ghe.com")          # GHE.com (data residency)
OctoPy(token=..., base_url="https://github.example.com/api/v3")     # GitHub Enterprise Server
```

GraphQL and upload URLs are derived automatically for each. Enterprise-only endpoints
(`gh.enterprise_admin`, `gh.scim`, enterprise Copilot, audit log, etc.) are included.

## API versions

OctoPy sends `X-GitHub-Api-Version: 2026-03-10`, the newest REST API version and the one the code
is generated from. GitHub still defaults to `2022-11-28` when no header is sent and supports it
until at least March 2028. For GHES URLs OctoPy defaults to `2022-11-28` (GHES added
`2026-03-10` in 3.21). Override with `OctoPy(api_version="2022-11-28")`.

## Errors, retries and rate limits

```python
from octopy import NotFoundError, RateLimitError, ValidationError, GitHubError

try:
    gh.repos.get("my-org", "nope")
except NotFoundError as err:
    print(err.status, err.message, err.documentation_url, err.request_id)
```

Every HTTP error subclasses `requests.HTTPError`, so existing `except requests.HTTPError` code
still works. Connection errors and 5xx on idempotent calls are retried with backoff.
Primary and secondary rate limits are handled by sleeping until reset / `Retry-After` (up to
`max_rate_limit_wait`, default 15 min); pass `wait_on_rate_limit=False` to get a
`RateLimitError` instead. `gh.last_response` exposes the latest status and headers.

## GraphQL

```python
gh.graphql("query($login: String!) { user(login: $login) { name } }", login="octocat")

query = """query($org: String!, $cursor: String) {
  organization(login: $org) {
    repositories(first: 100, after: $cursor) {
      nodes { name isArchived }
      pageInfo { hasNextPage endCursor }
    }
  }
}"""
for repo in gh.graphql_paginate(query, {"org": "my-org"}):
    print(repo["name"])
```

## Webhooks

```python
from octopy import verify_signature, parse_event

event = parse_event(request.headers, request.get_data(), secret=WEBHOOK_SECRET)
event["event"], event["action"], event["payload"]
```

## Copilot

```python
gh.copilot.list_copilot_seats("my-org")
gh.add_users_to_copilot(["mona", "hubot"])                 # convenience wrapper
records = gh.get_copilot_usage_report()                    # latest 28-day org report, parsed
records = gh.get_copilot_usage_report(scope="enterprise", day="2026-12-01")
```

GitHub retired the legacy Copilot `/usage` (early 2025) and `/metrics` (2 April 2026) endpoints.
The old `get_copilot_metrics_*` / `get_copilot_usage_*` methods now raise
`EndpointRetiredError` with migration guidance instead of failing with a confusing 404.

## Convenience methods from 0.1

The original helpers still work with the same signatures, using the client's `org`,
`enterprise` and `repo` as defaults: `list_org_rulesets`, `create_org_ruleset`,
`list_repo_rulesets(repo=...)`, `list_org_custom_properties`, `create_repo_custom_property`,
`add_users_to_copilot`, `search_repositories`, `compare_commits`, … They now call the correct
endpoints – see [CHANGELOG.md](CHANGELOG.md) for what was fixed.

## Keeping up with GitHub

The REST layer is generated from GitHub's official OpenAPI description
([github/rest-api-description](https://github.com/github/rest-api-description)), so new endpoints
arrive by regenerating rather than by hand-writing wrappers.

```bash
python scripts/generate.py --fetch                 # regenerate from the newest spec
python scripts/generate.py --fetch --check         # CI: is the checked-in code in sync?
python scripts/generate.py --fetch --api-version 2022-11-28
```

`.github/workflows/regenerate.yml` runs this weekly and opens a PR when GitHub adds, changes or
removes endpoints. Generated files live in `octopy/rest/` – don't edit them by hand.

## Development

```bash
pip install -e ".[app,test]"
pytest
```

The test suite builds a request for every one of the 1,608 operations and checks the method,
URL and body. Set `OCTOPY_SPEC_DIR` to a checkout of `rest-api-description/descriptions` to also
cross-check every route against the spec.

## Releasing

1. Bump `__version__` in `octopy/_version.py` and add a `CHANGELOG.md` entry; merge to `main`.
2. Tag and push: `git tag v0.2.1 && git push origin v0.2.1`.

`.github/workflows/release.yml` checks the tag matches the version, runs the tests, builds the
wheel and source archive, attests them, and attaches them to a GitHub Release with generated
notes. Publishing a release from the GitHub UI with a new `v*` tag works too.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.
