"""Health of an org's self-hosted Actions runners, grouped by label."""
import argparse
import json
import sys
from collections import defaultdict

from octopy import OctoPy


def runners(gh, org, label=None):
    out = []
    for r in gh.paginate(gh.actions.list_self_hosted_runners_for_org, org):
        labels = [lbl["name"] for lbl in r.get("labels") or []]
        if label and label not in labels:
            continue
        out.append({"name": r["name"], "status": r["status"], "busy": r.get("busy", False),
                    "os": r.get("os"), "labels": labels})
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("org")
    p.add_argument("--label", help="only runners with this label")
    p.add_argument("--json", help="write runner details to this file")
    args = p.parse_args(argv)
    rs = runners(OctoPy.from_env(), args.org, args.label)
    online = [r for r in rs if r["status"] == "online"]
    offline = [r for r in rs if r["status"] != "online"]
    busy = [r for r in online if r["busy"]]
    print(f"{len(rs)} runners: online={len(online)} (busy={len(busy)}) offline={len(offline)}")
    if offline:
        print("offline: " + ", ".join(r["name"] for r in offline))
    by_label = defaultdict(lambda: {"online": 0, "idle": 0, "offline": 0})
    for r in rs:
        for lbl in r["labels"]:
            s = by_label[lbl]
            if r["status"] == "online":
                s["online"] += 1
                s["idle"] += not r["busy"]
            else:
                s["offline"] += 1
    starved = [lbl for lbl, s in by_label.items() if s["idle"] == 0]
    for lbl, s in sorted(by_label.items()):
        print(f"  {lbl:<24} online={s['online']} idle={s['idle']} offline={s['offline']}")
    if starved:
        print("no idle runner for: " + ", ".join(sorted(starved)))
    if args.json:
        with open(args.json, "w") as fh:
            json.dump(rs, fh, indent=2)
    return 1 if offline else 0


if __name__ == "__main__":
    sys.exit(main())
