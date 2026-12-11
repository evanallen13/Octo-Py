"""A tour of OctoPy. Run with GITHUB_TOKEN and GITHUB_ORG set.

    python examples/quickstart.py
"""
from octopy import NotFoundError, OctoPy

gh = OctoPy.from_env()
org = gh.org

# Generated REST methods: gh.<namespace>.<method>
print("Rate limit:", gh.rate_limit.get()["resources"]["core"])
me = gh.users.get_authenticated()
print("Authenticated as", me["login"])

# Pagination across every page
repos = list(gh.paginate(gh.repos.list_for_org, org, type="all"))
print(f"{org} has {len(repos)} repositories")

# Wrapped list responses are unwrapped automatically
if repos:
    first = repos[0]["name"]
    runs = list(gh.paginate(gh.actions.list_workflow_runs_for_repo, org, first, max_pages=1))
    print(f"{first}: {len(runs)} recent workflow runs")

# Convenience methods kept from 0.1
print("Org rulesets:", [r["name"] for r in gh.list_org_rulesets()])

# Typed errors
try:
    gh.repos.get(org, "this-repo-does-not-exist")
except NotFoundError as err:
    print("Not found:", err.message)

# Anything not covered (or brand new): call the route directly
link = gh.request("GET /orgs/{org}/repos", org=org, per_page=1).headers.get("Link")
print("Link header:", link)
