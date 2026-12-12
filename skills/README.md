# Example agent skills

Ready-to-use [Agent Skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
built on OctoPy. Each folder has a `SKILL.md` (instructions the agent reads) and a `scripts/`
folder with a tested Python script that does the work.

| Skill | What it does |
| --- | --- |
| [github-org-audit](github-org-audit/) | Inventory every repo in an org (visibility, archived, default branch, rulesets) to CSV |
| [copilot-seat-report](copilot-seat-report/) | List Copilot seats and flag inactive ones |
| [actions-failure-triage](actions-failure-triage/) | Summarise recent failed workflow runs and the failing jobs/steps |
| [org-ruleset-rollout](org-ruleset-rollout/) | Create or update an org ruleset from JSON, dry-run by default |
| [security-alerts-summary](security-alerts-summary/) | Open Dependabot, code scanning and secret scanning alerts by severity and repo |
| [org-access-review](org-access-review/) | Owners, members without 2FA, outside collaborators and team admin grants to CSV |
| [runner-health](runner-health/) | Self-hosted runner status by label; exits non-zero when any runner is offline |

All skills install OctoPy from the **v0.2.0** GitHub release:

```bash
pip install "git+https://github.com/evanallen13/Octo-Py@v0.2.0"
```

To use one, copy its folder into your agent's skills directory (for Claude Code:
`.claude/skills/` in a project or `~/.claude/skills/`), or zip it and upload it as a skill.
Every script reads `GITHUB_TOKEN` (and `GITHUB_API_URL` for GHE.com/GHES) from the environment.
When a new release ships, update the version in each `SKILL.md`.
