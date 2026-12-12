"""Create or update an org ruleset from JSON (dry run unless --apply), using OctoPy."""
import argparse
import json
import sys

from octopy import OctoPy

FIELDS = ("name", "target", "enforcement", "bypass_actors", "conditions", "rules")


def plan(gh, org, definition):
    existing = next((r for r in gh.paginate(gh.repos.get_org_rulesets, org)
                     if r["name"] == definition["name"]), None)
    return ("update", existing["id"]) if existing else ("create", None)


def apply(gh, org, definition, action, ruleset_id):
    body = {k: definition[k] for k in FIELDS if k in definition}
    if action == "update":
        return gh.repos.update_org_ruleset(org, ruleset_id, **body)
    return gh.repos.create_org_ruleset(org, **body)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("org")
    p.add_argument("ruleset_json")
    p.add_argument("--apply", action="store_true", help="make the change (default: dry run)")
    args = p.parse_args(argv)
    with open(args.ruleset_json) as fh:
        definition = json.load(fh)
    gh = OctoPy.from_env()
    action, ruleset_id = plan(gh, args.org, definition)
    rules = ", ".join(r["type"] for r in definition.get("rules", []))
    print(f"Plan: {action} ruleset {definition['name']!r} in {args.org} "
          f"(target={definition.get('target')}, enforcement={definition['enforcement']}, "
          f"rules: {rules})" + (f" [id {ruleset_id}]" if ruleset_id else ""))
    if not args.apply:
        print("Dry run - nothing changed. Re-run with --apply to make this change.")
        return 0
    result = apply(gh, args.org, definition, action, ruleset_id)
    print(f"Done: ruleset id {result['id']} "
          f"https://github.com/organizations/{args.org}/settings/rules/{result['id']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
