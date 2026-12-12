"""Org access review: owners, members without 2FA, outside collaborators, team admin grants."""
import argparse
import csv
import sys

from octopy import ForbiddenError, OctoPy, ValidationError


def review(gh, org, team_repos=False):
    rows = []
    for m in gh.paginate(gh.orgs.list_members, org, role="admin"):
        rows.append({"kind": "owner", "who": m["login"], "detail": ""})
    try:
        for m in gh.paginate(gh.orgs.list_members, org, filter="2fa_disabled"):
            rows.append({"kind": "no_2fa", "who": m["login"], "detail": "member without 2FA"})
    except (ForbiddenError, ValidationError):
        rows.append({"kind": "no_2fa", "who": "?", "detail": "needs an org owner token"})
    for c in gh.paginate(gh.orgs.list_outside_collaborators, org):
        rows.append({"kind": "outside_collaborator", "who": c["login"], "detail": ""})
    for team in gh.paginate(gh.teams.list, org):
        rows.append({"kind": "team", "who": team["slug"],
                     "detail": f"privacy={team.get('privacy')}"})
        if team_repos:
            for repo in gh.paginate(gh.teams.list_repos_in_org, org, team["slug"]):
                perms = repo.get("permissions") or {}
                if perms.get("admin"):
                    rows.append({"kind": "team_admin_grant", "who": team["slug"],
                                 "detail": repo["full_name"]})
    return rows


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("org")
    p.add_argument("--out", default="access.csv")
    p.add_argument("--team-repos", action="store_true")
    args = p.parse_args(argv)
    rows = review(OctoPy.from_env(), args.org, args.team_repos)
    with open(args.out, "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["kind", "who", "detail"])
        writer.writeheader()
        writer.writerows(rows)
    count = lambda k: sum(r["kind"] == k and r["who"] != "?" for r in rows)  # noqa: E731
    print(f"owners={count('owner')} no_2fa={count('no_2fa')} "
          f"outside_collaborators={count('outside_collaborator')} teams={count('team')} "
          f"team_admin_grants={count('team_admin_grant')} -> {args.out}")
    for kind in ("owner", "no_2fa", "outside_collaborator"):
        names = [r["who"] for r in rows if r["kind"] == kind]
        if names and len(names) <= 25:
            print(f"  {kind}: {', '.join(names)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
