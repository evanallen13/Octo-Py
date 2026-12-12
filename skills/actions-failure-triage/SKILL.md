---
name: actions-failure-triage
description: Find recent failed GitHub Actions workflow runs in a repository and show which jobs and steps failed, grouped by workflow. Use when asked why CI is failing, what's broken in Actions, or for a CI health summary.
---

# Actions failure triage

1. Install OctoPy (once): `pip install "git+https://github.com/evanallen13/Octo-Py@v0.2.0"`
2. `GITHUB_TOKEN` needs Actions read access on the repo.
3. Run:
   ```bash
   python scripts/triage.py <owner> <repo> [--branch main] [--days 7] [--max-runs 50]
   ```
4. Summarise: failures per workflow, the most common failing job/step, and whether failures
   are recent regressions (first failure after a success) or long-running. Link the run URLs.
5. To dig into one failure, fetch its log with
   `gh.actions.download_job_logs_for_workflow_run(owner, repo, job_id)` (returns text) and
   quote only the relevant lines.
