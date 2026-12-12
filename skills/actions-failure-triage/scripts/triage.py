"""Summarise failed GitHub Actions runs and their failing jobs/steps using OctoPy."""
import argparse
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone

from octopy import OctoPy


def failures(gh, owner, repo, branch=None, days=7, max_runs=50):
    since = (datetime.now(timezone.utc) - timedelta(days=days)).strftime("%Y-%m-%d")
    filters = {"status": "failure", "created": f">={since}"}
    if branch:
        filters["branch"] = branch
    out = []
    for run in gh.paginate(gh.actions.list_workflow_runs_for_repo, owner, repo, **filters):
        if len(out) >= max_runs:
            break
        failed = []
        for job in gh.paginate(gh.actions.list_jobs_for_workflow_run, owner, repo, run["id"]):
            if job.get("conclusion") != "failure":
                continue
            step = next((s["name"] for s in job.get("steps") or []
                         if s.get("conclusion") == "failure"), "?")
            failed.append({"job": job["name"], "step": step, "job_id": job["id"]})
        out.append({"workflow": run["name"], "branch": run["head_branch"], "url": run["html_url"],
                    "created_at": run["created_at"], "jobs": failed})
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("owner")
    p.add_argument("repo")
    p.add_argument("--branch")
    p.add_argument("--days", type=int, default=7)
    p.add_argument("--max-runs", type=int, default=50)
    args = p.parse_args(argv)
    runs = failures(OctoPy.from_env(), args.owner, args.repo, args.branch, args.days, args.max_runs)
    if not runs:
        print(f"No failed runs in the last {args.days} days.")
        return 0
    by_wf = defaultdict(list)
    for r in runs:
        by_wf[r["workflow"]].append(r)
    steps = Counter(f"{j['job']} / {j['step']}" for r in runs for j in r["jobs"])
    print(f"{len(runs)} failed runs in the last {args.days} days")
    for wf, items in sorted(by_wf.items(), key=lambda kv: -len(kv[1])):
        print(f"\n{wf}: {len(items)} failures (latest {items[0]['created_at']})")
        for r in items[:5]:
            jobs = "; ".join(f"{j['job']} -> {j['step']}" for j in r["jobs"]) or "no failed jobs"
            print(f"  {r['branch']}: {jobs}\n    {r['url']}")
    print("\nMost common failing job / step:")
    for name, n in steps.most_common(5):
        print(f"  {n}x {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
