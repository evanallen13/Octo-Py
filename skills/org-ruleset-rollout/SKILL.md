---
name: org-ruleset-rollout
description: Create or update a GitHub organization ruleset (branch or tag protection across many repos) from a JSON definition, with a dry run first. Use when asked to roll out, standardise or update branch protection or rulesets across an org.
---

# Org ruleset rollout

1. Install OctoPy (once): `pip install "git+https://github.com/evanallen13/Octo-Py@v0.2.0"`
2. `GITHUB_TOKEN` must be an org admin token (classic `admin:org`, or fine-grained
   "Administration" org write).
3. Write or adapt a ruleset JSON — start from `examples/protect-default-branch.json`.
   Start with `"enforcement": "evaluate"` (report-only) unless the user asks for `active`.
4. **Always dry-run first** and show the user the plan:
   ```bash
   python scripts/rollout.py <org> examples/protect-default-branch.json
   ```
5. Only after the user confirms, apply:
   ```bash
   python scripts/rollout.py <org> examples/protect-default-branch.json --apply
   ```
   A ruleset with the same `name` is updated in place; otherwise a new one is created.
6. Report the ruleset ID and its settings URL.

Rule types and fields: https://docs.github.com/rest/orgs/rules
