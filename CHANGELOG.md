# Changelog

## Unreleased

### Added
- `skills/`: seven example agent skills built on OctoPy (org repo audit, Copilot seat report,
  Actions failure triage, org ruleset rollout, security alerts summary, org access review,
  self-hosted runner health), each with a tested script.
- `LICENSE` file (MIT), included in the built wheel.
- Docs for AI coding agents: `octopy/AGENT_GUIDE.md` (shipped in the package; print it with
  `python -m octopy guide`), `AGENTS.md` (plus `CLAUDE.md`) for agents working on the repo, and
  `llms.txt`.
- `python -m octopy find <route or words>` / `show <method>` and `octopy.find_operations()` /
  `octopy.describe()` to look up the method for any GitHub endpoint.

### Fixed
- Raw file contents requested with `Accept: application/vnd.github.raw+json` are returned as
  text even when the file is valid JSON (previously a `.json` file came back parsed as a dict).

### Changed
- Releases are published as GitHub Release assets (wheel + source archive, with a signed build
  attestation) instead of to PyPI. Push a `v*` tag to release; see "Releasing" in the README.
  The `PYPI_API_TOKEN` secret is no longer used.

## 0.2.0

### Added
- **Full GitHub REST API coverage**: 1,608 operations across 55 namespaces (`gh.repos`,
  `gh.actions`, `gh.code_scanning`, `gh.enterprise_admin`, `gh.copilot`, `gh.scim`, ...),
  generated from GitHub's official OpenAPI description for API version `2026-03-10`
  (Enterprise Cloud superset + github.com-only billing endpoints). Typed signatures and
  docstrings with links to GitHub's docs. Full list: `docs/ENDPOINTS.md`.
- `scripts/generate.py` and a weekly `regenerate.yml` workflow that opens a PR when GitHub's
  API changes; `ci.yml` runs tests on Python 3.10–3.14 and checks generated code is in sync.
- `gh.paginate()` / `gh.iter_pages()` (Link-header pagination, unwraps wrapped lists).
- `gh.request("METHOD /route", ...)` escape hatch and `gh.operation(operationId)` lookup.
- GraphQL: `gh.graphql()` and cursor-based `gh.graphql_paginate()`.
- GitHub App auth rewritten on PyJWT: installation lookup by org/repo, automatic token refresh
  (tokens expire after 1 hour), scoped tokens, `as_app()` for JWT-only endpoints,
  `as_installation()`.
- GHE.com and GitHub Enterprise Server support via `base_url` (GraphQL/upload URLs derived).
- Typed exceptions (`NotFoundError`, `ValidationError`, `RateLimitError`, ...), all subclasses of
  `requests.HTTPError`.
- Automatic retries for 5xx/connection errors; primary and secondary rate-limit handling.
- `OctoPy.from_env()`, `gh.last_response`, `verify_signature()` / `parse_event()` for webhooks,
  `get_copilot_usage_report()` for the current Copilot usage-metrics API, `search_topics()`,
  `search_labels()`.

### Fixed (bugs in 0.1.0)
- **The published wheel contained no code.** `setup.py` used `find_packages()` but `src/` had no
  `__init__.py` files and `OctoPy.py` wasn't listed, so `pip install Evan-Octo-Py` installed
  only metadata. Packaging moved to `pyproject.toml` with an importable `octopy` package.
- **Search hit the wrong endpoints when used through `OctoPy`.** The mixin's `__init__` (which
  set `base_url` to `.../search`) never ran, so `search_repositories()` called
  `GET /repositories` (a list of all public repos) and silently ignored the query; other
  search methods returned 404s or unrelated data.
- **Copilot seat management used non-existent routes** (`/orgs/{org}/copilot/seats...`). Now
  `/copilot/billing/seats`, `/copilot/billing/selected_users|selected_teams`, and
  `/members/{username}/copilot`, with the `selected_usernames` / `selected_teams` body fields
  GitHub expects (0.1 sent `users` / `teams`).
- **Custom properties used non-existent routes** (`/custom_properties`). Now
  `/orgs/{org}/properties/schema[/{name}]` for definitions and
  `/repos/{owner}/{repo}/properties/values` for repository values.
  `update_org_custom_property()` previously sent a `PATCH` that GitHub doesn't support; it now
  merges with the current definition and `PUT`s it.
- **Every delete method crashed** with `JSONDecodeError`: GitHub answers `204 No Content` and the
  code always called `response.json()`. Empty responses now return `None`.
- **Repository-level methods crashed** with `AttributeError` because `OctoPy` never set
  `self.repo`. Pass `repo=` to the client or to each method.
- **The README's GitHub App example raised `TypeError`** (`token` was a required positional
  argument). `token` is optional now.
- App auth always used the *first* installation, so multi-org Apps acted on the wrong org, and
  the token was never refreshed (requests failed after one hour).
- List methods returned only the first 30 results; `list_org_rulesets()` and
  `list_repo_rulesets()` now return every page.
- Requests now send `X-GitHub-Api-Version` and a `User-Agent`, and reuse one connection pool.

### Changed
- Import path is `from octopy import OctoPy` (as the README always said); the top-level
  `OctoPy.py`, `src/api/` and `main.py` were removed. See `examples/quickstart.py`.
- `get_copilot_metrics_*` and `get_copilot_usage_*` raise `EndpointRetiredError`: GitHub shut
  those endpoints down (`/usage` in early 2025, `/metrics` on 2026-04-02). Use
  `get_copilot_usage_report()` or `gh.copilot.copilot_organization_usage_metrics()`.
- PyGithub is no longer a dependency; GitHub App support is the optional `[app]` extra.
- Python 3.10+ (3.6–3.9 are end-of-life, and GitHub-hosted runners no longer offer 3.9).
