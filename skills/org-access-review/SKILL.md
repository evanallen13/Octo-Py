---
name: org-access-review
description: Run a GitHub organization access review - owners, members without 2FA, outside collaborators and teams with admin rights on repos - and export it to CSV. Use for quarterly access reviews, audits, offboarding checks or "who has admin" questions.
---

# Org access review

1. Install OctoPy (once): `pip install "git+https://github.com/evanallen13/Octo-Py@v0.2.0"`
2. `GITHUB_TOKEN` must belong to an org owner (classic `read:org` + `repo`, or fine-grained org
   "Members" and "Administration" read). The 2FA filter only works for owners.
3. Run:
   ```bash
   python scripts/access_review.py <org> --out access.csv [--team-repos]
   ```
   `--team-repos` lists every team's repo permissions (one call per team) to find admin grants.
4. Report: number of owners (flag if more than ~3 or fewer than 2), members without 2FA,
   outside collaborators, and teams with `admin` on repos. Attach the CSV.
5. This skill only reads. Don't remove members or change permissions unless the user asks and
   confirms each change.
