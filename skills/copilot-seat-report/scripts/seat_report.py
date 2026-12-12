"""List Copilot seats in an org and flag inactive ones, using OctoPy."""
import argparse
import csv
import sys
from datetime import datetime, timedelta, timezone

from octopy import OctoPy


def seat_rows(gh, org, inactive_days=30):
    cutoff = datetime.now(timezone.utc) - timedelta(days=inactive_days)
    rows = []
    for seat in gh.paginate(gh.copilot.list_copilot_seats, org):
        last = seat.get("last_activity_at")
        last_dt = datetime.fromisoformat(last.replace("Z", "+00:00")) if last else None
        rows.append({
            "login": (seat.get("assignee") or {}).get("login"),
            "team": (seat.get("assigning_team") or {}).get("slug", ""),
            "plan": seat.get("plan_type", ""),
            "created_at": seat.get("created_at"),
            "last_activity_at": last or "",
            "last_editor": seat.get("last_activity_editor") or "",
            "pending_cancellation": seat.get("pending_cancellation_date") or "",
            "status": "never used" if not last_dt else ("inactive" if last_dt < cutoff else "active"),
        })
    return rows


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("org")
    p.add_argument("--inactive-days", type=int, default=30)
    p.add_argument("--out", default="seats.csv")
    args = p.parse_args(argv)
    rows = seat_rows(OctoPy.from_env(), args.org, args.inactive_days)
    with open(args.out, "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]) if rows else ["login"])
        writer.writeheader()
        writer.writerows(rows)
    counts = {s: sum(r["status"] == s for r in rows) for s in ("active", "inactive", "never used")}
    pending = sum(bool(r["pending_cancellation"]) for r in rows)
    print(f"{len(rows)} seats -> {args.out}; {counts}; pending cancellation: {pending}")
    inactive = [r["login"] for r in rows if r["status"] != "active"]
    if inactive and len(inactive) <= 25:
        print("inactive/never used:", ", ".join(inactive))
    return 0


if __name__ == "__main__":
    sys.exit(main())
