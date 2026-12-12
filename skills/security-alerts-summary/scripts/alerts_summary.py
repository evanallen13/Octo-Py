"""Summarise open security alerts across an org (Dependabot, code scanning, secret scanning)."""
import argparse
import json
import sys
from collections import Counter

from octopy import ForbiddenError, NotFoundError, OctoPy

ORDER = ["critical", "high", "medium", "low", "warning", "note", "error", "unknown"]


def _severity(tool, alert):
    if tool == "dependabot":
        return (alert.get("security_advisory") or {}).get("severity") or "unknown"
    if tool == "code_scanning":
        rule = alert.get("rule") or {}
        return rule.get("security_severity_level") or rule.get("severity") or "unknown"
    return "secret"


def collect(gh, org):
    sources = {
        "dependabot": (gh.dependabot.list_alerts_for_org, {"state": "open"}),
        "code_scanning": (gh.code_scanning.list_alerts_for_org, {"state": "open"}),
        "secret_scanning": (gh.secret_scanning.list_alerts_for_org,
                            {"state": "open", "hide_secret": True}),
    }
    results = {}
    for tool, (method, params) in sources.items():
        try:
            alerts = list(gh.paginate(method, org, **params))
        except (ForbiddenError, NotFoundError) as err:
            results[tool] = {"unavailable": err.message}
            continue
        results[tool] = {
            "total": len(alerts),
            "by_severity": dict(Counter(_severity(tool, a) for a in alerts)),
            "by_repo": dict(Counter((a.get("repository") or {}).get("name", "?") for a in alerts)),
            "secret_types": dict(Counter(a.get("secret_type_display_name") or a.get("secret_type")
                                         for a in alerts)) if tool == "secret_scanning" else {},
        }
    return results


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("org")
    p.add_argument("--top", type=int, default=10)
    p.add_argument("--json", help="also write the full summary to this file")
    args = p.parse_args(argv)
    results = collect(OctoPy.from_env(), args.org)
    for tool, r in results.items():
        if "unavailable" in r:
            print(f"{tool}: unavailable ({r['unavailable']})")
            continue
        sev = sorted(r["by_severity"].items(),
                     key=lambda kv: ORDER.index(kv[0]) if kv[0] in ORDER else 99)
        print(f"{tool}: {r['total']} open  " + "  ".join(f"{k}={v}" for k, v in sev))
        for repo, n in Counter(r["by_repo"]).most_common(args.top):
            print(f"    {n:>4}  {repo}")
        if r["secret_types"]:
            print("    types: " + ", ".join(f"{k} x{v}" for k, v in r["secret_types"].items()))
    if args.json:
        with open(args.json, "w") as fh:
            json.dump(results, fh, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
