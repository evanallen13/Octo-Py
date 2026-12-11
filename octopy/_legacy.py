"""The original OctoPy convenience methods, kept so existing scripts keep working.

They now delegate to the generated REST namespaces, which fixes several
endpoints the 0.1 release called incorrectly (see CHANGELOG.md). They use the
``org`` / ``enterprise`` / ``repo`` given to the client as defaults.
"""
from __future__ import annotations

from typing import TYPE_CHECKING, Any, Dict, List, Optional

from .exceptions import ConfigurationError, EndpointRetiredError

if TYPE_CHECKING:  # pragma: no cover
    from .client import OctoPy

_METRICS_RETIRED = (
    "GitHub closed down the legacy Copilot metrics/usage APIs that {name}() called "
    "(/copilot/usage was retired in early 2025, /copilot/metrics on 2026-04-02). "
    "Use get_copilot_usage_report(scope='organization'|'enterprise') or "
    "gh.copilot.copilot_organization_usage_metrics(org) instead."
)


class LegacyMixin:
    org: Optional[str]
    enterprise: Optional[str]
    repo: Optional[str]

    # ------------------------------------------------------------------ helpers
    def _need(self, attr: str, value: Optional[str] = None) -> str:
        value = value or getattr(self, attr, None)
        if not value:
            raise ConfigurationError(f"This method needs {attr}=...; pass it to OctoPy(...) "
                                     f"or to the method")
        return value

    def _retired(self, name: str):
        raise EndpointRetiredError(_METRICS_RETIRED.format(name=name))

    # ------------------------------------------------------------------ Copilot
    def get_copilot_metrics_enterprise(self: "OctoPy") -> Any:
        """Retired by GitHub - see :meth:`get_copilot_usage_report`."""
        self._retired("get_copilot_metrics_enterprise")

    def get_copilot_metrics_org(self: "OctoPy") -> Any:
        """Retired by GitHub - see :meth:`get_copilot_usage_report`."""
        self._retired("get_copilot_metrics_org")

    def get_copilot_metrics_team(self: "OctoPy", team_slug: str) -> Any:
        """Retired by GitHub - team-level metrics have no direct replacement."""
        self._retired("get_copilot_metrics_team")

    def get_copilot_usage_enterprise(self: "OctoPy") -> Any:
        """Retired by GitHub - see :meth:`get_copilot_usage_report`."""
        self._retired("get_copilot_usage_enterprise")

    def get_copilot_usage_org(self: "OctoPy") -> Any:
        """Retired by GitHub - see :meth:`get_copilot_usage_report`."""
        self._retired("get_copilot_usage_org")

    def get_copilot_usage_team(self: "OctoPy", team_slug: str) -> Any:
        """Retired by GitHub - team-level usage has no direct replacement."""
        self._retired("get_copilot_usage_team")

    def get_copilot_usage_report(self: "OctoPy", scope: str = "organization",
                                 day: Optional[str] = None, download: bool = True) -> Any:
        """Fetch a Copilot usage-metrics report (the current API).

        Args:
            scope: ``"organization"`` (uses ``org``) or ``"enterprise"`` (uses ``enterprise``).
            day: ``YYYY-MM-DD`` for a single-day report; omit for the latest 28-day report.
            download: Download and parse the report files (NDJSON) into a list of
                records. With ``False`` you get GitHub's response with ``download_links``.
        """
        from .client import parse_ndjson

        if scope in ("org", "organization"):
            org = self._need("org")
            meta = (self.copilot.copilot_organization_one_day_usage_metrics(org, day=day) if day
                    else self.copilot.copilot_organization_usage_metrics(org))
        elif scope == "enterprise":
            ent = self._need("enterprise")
            meta = (self.copilot.copilot_enterprise_one_day_usage_metrics(ent, day=day) if day
                    else self.copilot.copilot_enterprise_usage_metrics(ent))
        else:
            raise ValueError("scope must be 'organization' or 'enterprise'")
        if not download or not meta:
            return meta
        records: List[Any] = []
        for link in meta.get("download_links", []):
            records.extend(parse_ndjson(self.download(link)))
        return records

    def list_copilot_seats_org(self: "OctoPy", per_page: int = 30, page: int = 1) -> Any:
        """One page of Copilot seat assignments. For all seats use
        ``gh.paginate(gh.copilot.list_copilot_seats, org)``."""
        return self.copilot.list_copilot_seats(self._need("org"), per_page=per_page, page=page)

    def get_copilot_seat_user(self: "OctoPy", username: str) -> Any:
        """Copilot seat details for one user in ``org``."""
        return self.copilot.get_copilot_seat_details_for_user(self._need("org"), username)

    def add_users_to_copilot(self: "OctoPy", usernames: List[str]) -> Any:
        """Assign Copilot seats to users in ``org``."""
        return self.copilot.add_copilot_seats_for_users(self._need("org"),
                                                        selected_usernames=list(usernames))

    def remove_users_from_copilot(self: "OctoPy", usernames: List[str]) -> Any:
        """Remove users' Copilot seats in ``org`` (pending cancellation)."""
        return self.copilot.cancel_copilot_seat_assignment_for_users(
            self._need("org"), selected_usernames=list(usernames))

    def add_teams_to_copilot(self: "OctoPy", team_slugs: List[str]) -> Any:
        """Assign Copilot seats to every member of these teams in ``org``."""
        return self.copilot.add_copilot_seats_for_teams(self._need("org"),
                                                        selected_teams=list(team_slugs))

    def remove_teams_from_copilot(self: "OctoPy", team_slugs: List[str]) -> Any:
        """Remove these teams' Copilot seats in ``org``."""
        return self.copilot.cancel_copilot_seat_assignment_for_teams(
            self._need("org"), selected_teams=list(team_slugs))

    # ------------------------------------------------------------------ Rulesets
    def list_org_rulesets(self: "OctoPy") -> List[Any]:
        """All rulesets in ``org`` (every page)."""
        return list(self.paginate(self.repos.get_org_rulesets, self._need("org")))

    def get_org_ruleset(self: "OctoPy", ruleset_id: int) -> Any:
        return self.repos.get_org_ruleset(self._need("org"), ruleset_id)

    def create_org_ruleset(self: "OctoPy", ruleset_data: Dict[str, Any]) -> Any:
        return self.repos.create_org_ruleset(self._need("org"), **ruleset_data)

    def update_org_ruleset(self: "OctoPy", ruleset_id: int, ruleset_data: Dict[str, Any]) -> Any:
        return self.repos.update_org_ruleset(self._need("org"), ruleset_id, **ruleset_data)

    def delete_org_ruleset(self: "OctoPy", ruleset_id: int) -> None:
        return self.repos.delete_org_ruleset(self._need("org"), ruleset_id)

    def list_repo_rulesets(self: "OctoPy", repo: Optional[str] = None) -> List[Any]:
        """All rulesets on ``org/repo`` (every page)."""
        return list(self.paginate(self.repos.get_repo_rulesets, self._need("org"),
                                  self._need("repo", repo)))

    def get_repo_ruleset(self: "OctoPy", ruleset_id: int, repo: Optional[str] = None) -> Any:
        return self.repos.get_repo_ruleset(self._need("org"), self._need("repo", repo), ruleset_id)

    def create_repo_ruleset(self: "OctoPy", ruleset_data: Dict[str, Any],
                            repo: Optional[str] = None) -> Any:
        return self.repos.create_repo_ruleset(self._need("org"), self._need("repo", repo),
                                              **ruleset_data)

    def update_repo_ruleset(self: "OctoPy", ruleset_id: int, ruleset_data: Dict[str, Any],
                            repo: Optional[str] = None) -> Any:
        return self.repos.update_repo_ruleset(self._need("org"), self._need("repo", repo),
                                              ruleset_id, **ruleset_data)

    def delete_repo_ruleset(self: "OctoPy", ruleset_id: int, repo: Optional[str] = None) -> None:
        return self.repos.delete_repo_ruleset(self._need("org"), self._need("repo", repo),
                                              ruleset_id)

    # ------------------------------------------------------------------ Custom properties
    def list_org_custom_properties(self: "OctoPy") -> Any:
        """Custom property definitions (schema) for ``org``."""
        return self.orgs.custom_properties_for_repos_get_organization_definitions(self._need("org"))

    def get_org_custom_property(self: "OctoPy", property_name: str) -> Any:
        return self.orgs.custom_properties_for_repos_get_organization_definition(
            self._need("org"), property_name)

    def create_org_custom_property(self: "OctoPy", property_name: str,
                                   property_data: Dict[str, Any]) -> Any:
        """Create (or replace) a property definition; needs at least ``value_type``."""
        return self.orgs.custom_properties_for_repos_create_or_update_organization_definition(
            self._need("org"), property_name, **property_data)

    def update_org_custom_property(self: "OctoPy", property_name: str,
                                   property_data: Dict[str, Any]) -> Any:
        """Partially update a definition: fetches it, merges ``property_data``, saves."""
        current = self.get_org_custom_property(property_name) or {}
        keep = ("value_type", "required", "default_value", "description", "allowed_values",
                "values_editable_by", "regex", "require_explicit_values")
        merged = {k: current[k] for k in keep if k in current}
        merged.update(property_data)
        return self.create_org_custom_property(property_name, merged)

    def delete_org_custom_property(self: "OctoPy", property_name: str) -> None:
        return self.orgs.custom_properties_for_repos_delete_organization_definition(
            self._need("org"), property_name)

    def list_repo_custom_properties(self: "OctoPy", repo: Optional[str] = None) -> Any:
        """Custom property *values* set on ``org/repo``."""
        return self.repos.custom_properties_for_repos_get_repository_values(
            self._need("org"), self._need("repo", repo))

    def get_repo_custom_property(self: "OctoPy", property_name: str,
                                 repo: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """``{"property_name": ..., "value": ...}`` for one property, or ``None`` if unset."""
        for item in self.list_repo_custom_properties(repo) or []:
            if item.get("property_name") == property_name:
                return item
        return None

    def _set_repo_property(self: "OctoPy", property_name: str, value: Any,
                           repo: Optional[str]) -> Any:
        return self.repos.custom_properties_for_repos_create_or_update_repository_values(
            self._need("org"), self._need("repo", repo),
            properties=[{"property_name": property_name, "value": value}])

    def create_repo_custom_property(self: "OctoPy", property_name: str, property_data: Any,
                                    repo: Optional[str] = None) -> Any:
        """Set a property value on a repo. ``property_data`` may be the value itself or
        ``{"value": ...}``."""
        value = property_data.get("value") if isinstance(property_data, dict) else property_data
        return self._set_repo_property(property_name, value, repo)

    def update_repo_custom_property(self: "OctoPy", property_name: str, property_data: Any,
                                    repo: Optional[str] = None) -> Any:
        return self.create_repo_custom_property(property_name, property_data, repo)

    def delete_repo_custom_property(self: "OctoPy", property_name: str,
                                    repo: Optional[str] = None) -> Any:
        """Unset a property value on a repo (GitHub removes it when set to null)."""
        return self._set_repo_property(property_name, None, repo)

    # ------------------------------------------------------------------ Search
    def search_repositories(self: "OctoPy", query: str, sort: str = "stars",
                            order: str = "desc") -> Any:
        return self.search.repos(q=query, sort=sort, order=order)

    def search_code(self: "OctoPy", query: str) -> Any:
        return self.search.code(q=query)

    def search_issues(self: "OctoPy", query: str, sort: str = "created",
                      order: str = "desc") -> Any:
        return self.search.issues_and_pull_requests(q=query, sort=sort, order=order)

    def search_commits(self: "OctoPy", query: str) -> Any:
        return self.search.commits(q=query)

    def search_users(self: "OctoPy", query: str) -> Any:
        return self.search.users(q=query)

    def search_topics(self: "OctoPy", query: str) -> Any:
        return self.search.topics(q=query)

    def search_labels(self: "OctoPy", repository_id: int, query: str) -> Any:
        return self.search.labels(repository_id=repository_id, q=query)

    # ------------------------------------------------------------------ Commits
    def compare_commits(self: "OctoPy", repo: str, base_commit: str, head_commit: str,
                        owner: Optional[str] = None) -> Any:
        """Compare ``base...head`` in ``owner/repo`` (``owner`` defaults to ``org``)."""
        return self.repos.compare_commits(self._need("org", owner), repo,
                                          f"{base_commit}...{head_commit}")
