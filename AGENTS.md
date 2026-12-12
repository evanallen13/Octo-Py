# AGENTS.md

Instructions for AI coding agents (Copilot, Claude Code, Codex, Cursor, etc.) working in this
repository. If you are writing code that *uses* OctoPy in another project, read
[octopy/AGENT_GUIDE.md](octopy/AGENT_GUIDE.md) instead (also `python -m octopy guide`).

## What this is

OctoPy (`import octopy`, distribution `Evan-Octo-Py`) is a Python client for the whole GitHub
REST API plus GraphQL. Almost all of the code is generated from GitHub's OpenAPI description.

## Layout

| Path | What | Edit by hand? |
| --- | --- | --- |
| `octopy/rest/*.py` (except `_base.py`) | 55 generated namespaces, 1,608 methods | **No** – regenerate |
| `octopy/rest/__init__.py`, `octopy/rest/_meta.py` | Generated index and spec metadata | **No** |
| `docs/ENDPOINTS.md` | Generated endpoint reference | **No** |
| `octopy/rest/_base.py` | `@endpoint` decorator, `Endpoint`, `NOT_SET` | Yes |
| `octopy/_http.py` | Session, retries, rate limits, response decoding, pagination | Yes |
| `octopy/client.py` | `OctoPy` class: auth wiring, `request`, `paginate`, GraphQL | Yes |
| `octopy/auth.py` | Token, GitHub App JWT and installation auth | Yes |
| `octopy/_legacy.py` | 0.1-era convenience methods (keep signatures stable) | Yes |
| `octopy/discovery.py`, `octopy/__main__.py` | `find_operations` and the `python -m octopy` CLI | Yes |
| `octopy/AGENT_GUIDE.md` | Usage guide shipped in the package | Yes |
| `scripts/generate.py` | The code generator | Yes |
| `skills/` | Example agent skills; scripts tested in `tests/test_skills.py` | Yes |

## Commands

```bash
pip install -e ".[app,test]"                     # dev install
pytest -q                                        # full suite (~1,660 tests, a few seconds)
python scripts/generate.py --fetch               # regenerate from the newest GitHub spec
python scripts/generate.py --fetch --check       # verify generated files match the recorded spec
python -m octopy find <route or words>           # look up a generated method
```

To cross-check every route against a local spec checkout:
`OCTOPY_SPEC_DIR=path/to/rest-api-description/descriptions pytest -q`.

## Rules

- **Never hand-edit generated files.** Change `scripts/generate.py` (or `_base.py`), regenerate,
  and commit the generator change together with the regenerated output. CI's
  `generated-code-in-sync` job fails otherwise.
- Keep the public API backwards compatible: 0.1 helper names/signatures in `_legacy.py`, the
  `OctoPy(token, org, enterprise, app_id, key_path)` positional order, and errors subclassing
  `requests.HTTPError`.
- A client attribute must never shadow a namespace (`gh.rate_limit`, `gh.search`, ...);
  `tests/test_all_endpoints.py` checks this.
- Never send credentials to non-GitHub hosts (`Requester` only adds `Authorization` for the
  API, uploads and GraphQL hosts). Don't log tokens.
- Runtime dependencies are `requests` and `urllib3` only; anything else goes in an extra.
- Supported Python: 3.10–3.14. Use `from __future__ import annotations`; no 3.11+ only syntax.
- Add tests with `responses` for transport/auth behaviour; `tests/test_all_endpoints.py` already
  covers request building for every generated operation.
- Update `CHANGELOG.md` (under "Unreleased") for user-visible changes, and
  `octopy/AGENT_GUIDE.md` if usage changes.

## Releasing

Bump `__version__` in `octopy/_version.py`, merge to `main`, then a maintainer pushes the tag
`v<version>`. `.github/workflows/release.yml` tests, builds, attests and publishes the GitHub
Release. Agents should not create tags or releases.
