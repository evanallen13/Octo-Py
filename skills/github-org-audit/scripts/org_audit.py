"""Inventory an organization's repositories to CSV using OctoPy."""
import argparse
import csv
import sys
from datetime import datetime, timedelta, timezone

from octopy import OctoPy

FIELDS = ["name", "visibility", "archived", "fork", "default_branch", "pushed_at", "stale",
          "language", "open_issues", "rulesets"]


def audit(gh, org, include_archived=False, rulesets=False):
    cutoff = datetime.now(timezone.utc) - timedelta(days=365)
    rows = []
    for repo in gh.paginate(gh.repos.list_for_org, org, type="all"):
        if repo["archived"] and not include_archived:
            continue
        pushed = repo.get("pushed_at")
        stale = bool(pushed) and datetime.fromisoformat(pushed.replace("Z", "+00:00")) < cutoff
        row = {
            "name": repo["name"], "visibility": repo.get("visibility"), "archived": repo["archived"],
            "fork": repo["fork"], "default_branch": repo.get("default_branch"), "pushed_at": pushed,
            "stale": stale, "language": repo.get("language"),
            "open_issues": repo.get("open_issues_count"), "rulesets": "",
        }
        if rulesets:
            names = [r["name"] for r in gh.paginate(gh.repos.get_repo_rulesets, org, repo["name"],
                                                    includes_parents=True)]
            row["rulesets"] = ";".join(names)
        rows.append(row)
    return rows


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("org")
    p.add_argument("--out", default="repos.csv")
    p.add_argument("--include-archived", action="store_true")
    p.add_argument("--rulesets", action="store_true", help="also list rulesets (1 call per repo)")
    args = p.parse_args(argv)
    rows = audit(OctoPy.from_env(), args.org, args.include_archived, args.rulesets)
    with open(args.out, "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    vis = {}
    for r in rows:
        vis[r["visibility"]] = vis.get(r["visibility"], 0) + 1
    print(f"{len(rows)} repos -> {args.out}; by visibility: {vis}; "
          f"stale (>12 months): {sum(r['stale'] for r in rows)}")
    if args.rulesets:
        print(f"no ruleset: {sum(1 for r in rows if not r['rulesets'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
