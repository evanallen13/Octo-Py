"""Command-line helpers, mainly for AI coding agents and quick lookups.

    python -m octopy guide                      # how to use OctoPy (for agents)
    python -m octopy find GET /orgs/{org}/repos # which method calls this route?
    python -m octopy find create issue comment  # search by words
    python -m octopy show repos.list_for_org    # full signature and docs
    python -m octopy --version
"""
from __future__ import annotations

import argparse
import json
import sys
from importlib import resources
from typing import List, Optional

from ._version import __version__
from .discovery import describe, find_operations
from .rest._meta import API_VERSION, OPERATION_COUNT


def read_guide() -> str:
    """The agent usage guide shipped inside the package."""
    return resources.files("octopy").joinpath("AGENT_GUIDE.md").read_text(encoding="utf-8")


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m octopy",
        description=f"OctoPy {__version__}: {OPERATION_COUNT} GitHub REST operations "
                    f"(API {API_VERSION}).")
    parser.add_argument("--version", action="version", version=f"octopy {__version__}")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("guide", help="print the usage guide for AI agents")
    find = sub.add_parser("find", help="search operations by route or words")
    find.add_argument("query", nargs="+")
    find.add_argument("-n", "--limit", type=int, default=15)
    find.add_argument("--json", action="store_true", help="machine-readable output")
    show = sub.add_parser("show", help="full details for one method or operationId")
    show.add_argument("target", help="e.g. repos.list_for_org or repos/list-for-org")
    args = parser.parse_args(argv)

    if args.command == "guide":
        print(read_guide())
    elif args.command == "find":
        results = find_operations(" ".join(args.query), limit=args.limit)
        if args.json:
            print(json.dumps(results, indent=2))
        elif not results:
            print("No matches. Try fewer or different words, or a route like "
                  "'GET /repos/{owner}/{repo}/pulls'.", file=sys.stderr)
            return 1
        else:
            for r in results:
                print(f"{r['signature']}\n    {r['http']}  -  {r['summary']}")
    elif args.command == "show":
        try:
            info = describe(args.target)
        except (KeyError, AttributeError) as exc:
            print(f"Not found: {exc}. Try: python -m octopy find <words>", file=sys.stderr)
            return 1
        print(f"{info['signature']}\n\n{info['doc']}")
    else:
        parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
