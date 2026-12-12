---
name: copilot-seat-report
description: Report GitHub Copilot seat assignments for an organization and flag seats with no recent activity. Use when asked about Copilot seats, licences, inactive Copilot users or reclaiming seats.
---

# Copilot seat report

1. Install OctoPy (once): `pip install "git+https://github.com/evanallen13/Octo-Py@v0.2.0"`
2. `GITHUB_TOKEN` needs the `manage_billing:copilot` or `read:org` scope (classic PAT), or
   "GitHub Copilot Business" org read permission (fine-grained / GitHub App).
3. Run:
   ```bash
   python scripts/seat_report.py <org> --inactive-days 30 --out seats.csv
   ```
4. Report total seats, active vs inactive, never-used seats, and seats pending cancellation.
   List inactive users if there are 25 or fewer.
5. **Never remove seats unless the user explicitly asks.** If they do, confirm the exact list,
   then call `gh.copilot.cancel_copilot_seat_assignment_for_users(org, selected_usernames=[...])`.

For usage metrics (not seats) use `gh.get_copilot_usage_report(scope="organization")`.
