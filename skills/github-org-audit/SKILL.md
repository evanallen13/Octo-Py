---
name: github-org-audit
description: Inventory every repository in a GitHub organization (visibility, archived status, default branch, last push, rulesets) and write it to CSV. Use when asked to audit, inventory or report on an org's repos.
---

# GitHub org audit

1. Install OctoPy (once): `pip install "git+https://github.com/evanallen13/Octo-Py@v0.2.0"`
2. Make sure `GITHUB_TOKEN` is set (needs read access to the org's repos; add `GITHUB_API_URL` for GHE.com/GHES).
3. Run:
   ```bash
   python scripts/org_audit.py <org> --out repos.csv [--include-archived] [--rulesets]
   ```
   `--rulesets` adds one API call per repo, so skip it for very large orgs unless asked.
4. Summarise for the user: total repos, public/private/internal counts, archived count, repos not
   pushed in 12+ months, and (with `--rulesets`) repos with no ruleset. Attach the CSV.

Notes: results cover what the token can see. For anything else, find the OctoPy method with
`python -m octopy find <route or words>` rather than guessing.
