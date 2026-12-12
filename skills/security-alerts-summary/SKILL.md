---
name: security-alerts-summary
description: Summarise open Dependabot, code scanning and secret scanning alerts across a GitHub organization by severity and repository. Use when asked about an org's security posture, open vulnerabilities, leaked secrets or GHAS alert backlog.
---

# Security alerts summary

1. Install OctoPy (once): `pip install "git+https://github.com/evanallen13/Octo-Py@v0.2.0"`
2. `GITHUB_TOKEN` needs org security read access (classic `security_events` + `read:org`, or
   fine-grained org "Security alerts"/"Secret scanning alerts" read). Org owners or security managers only.
3. Run:
   ```bash
   python scripts/alerts_summary.py <org> [--top 10] [--json alerts.json]
   ```
4. Report counts per tool and severity, the repos with the most critical/high alerts, and open
   secret scanning alerts first (they are the most urgent). If a tool shows "unavailable", say
   that feature isn't enabled or the token can't see it — don't call it zero.
5. **Never print secret values.** The script requests alerts with `hide_secret=true`.
