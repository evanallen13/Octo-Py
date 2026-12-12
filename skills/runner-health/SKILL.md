---
name: runner-health
description: Check the health of an organization's self-hosted GitHub Actions runners - offline, busy and idle runners, grouped by label. Use when jobs are stuck queued, when asked about runner capacity, or for a runner fleet status check.
---

# Self-hosted runner health

1. Install OctoPy (once): `pip install "git+https://github.com/evanallen13/Octo-Py@v0.2.0"`
2. `GITHUB_TOKEN` needs org "Self-hosted runners" read (classic `admin:org`).
3. Run:
   ```bash
   python scripts/runner_health.py <org> [--label linux] [--json runners.json]
   ```
4. Report online/offline/busy counts, offline runner names, and labels with no idle online
   runner (jobs targeting those labels will queue). Exit code is 1 when any runner is offline,
   so it also works as a scheduled check.
5. Don't remove runners unless asked; offline runners may be autoscaled or under maintenance.
