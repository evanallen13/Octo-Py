import requests

class Copilot:
    def __init__(self, token: str, org: str, enterprise: str = None):
        self.base_url = "https://api.github.com"
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json"
        }
        self.org = org
        self.enterprise = enterprise

    ## Copilot Metrics ##
    
    def get_copilot_metrics_enterprise(self) -> dict:
        """Get Copilot metrics for an enterprise."""
        url = f"{self.base_url}/enterprises/{self.enterprise}/copilot/metrics"
        response = requests.get(url, headers=self.headers, timeout=30)
        response.raise_for_status()
        return response.json()

    def get_copilot_metrics_org(self) -> dict:
        """Get Copilot metrics for an organization."""
        url = f"{self.base_url}/orgs/{self.org}/copilot/metrics"
        response = requests.get(url, headers=self.headers, timeout=30)
        response.raise_for_status()
        return response.json()

    def get_copilot_metrics_team(self, team_slug: str) -> dict:
        """Get Copilot metrics for a team."""
        url = f"{self.base_url}/orgs/{self.org}/teams/{team_slug}/copilot/metrics"
        response = requests.get(url, headers=self.headers, timeout=30)
        response.raise_for_status()
        return response.json()

    ## Copilot Usage Metrics ##
    
    def get_copilot_usage_enterprise(self) -> dict:
        """Get Copilot usage summary for enterprise members."""
        url = f"{self.base_url}/enterprises/{self.enterprise}/copilot/usage"
        response = requests.get(url, headers=self.headers, timeout=30)
        response.raise_for_status()
        return response.json()

    def get_copilot_usage_org(self) -> dict:
        """Get Copilot usage summary for organization members."""
        url = f"{self.base_url}/orgs/{self.org}/copilot/usage"
        response = requests.get(url, headers=self.headers, timeout=30)
        response.raise_for_status()
        return response.json()

    def get_copilot_usage_team(self, team_slug: str) -> dict:
        """Get Copilot usage summary for a team."""
        url = f"{self.base_url}/orgs/{self.org}/teams/{team_slug}/copilot/usage"
        response = requests.get(url, headers=self.headers, timeout=30)
        response.raise_for_status()
        return response.json()

    ## Copilot User Management ##
    
    def list_copilot_seats_org(self, per_page: int = 30, page: int = 1) -> dict:
        """List all Copilot seat assignments for an organization with pagination."""
        url = f"{self.base_url}/orgs/{self.org}/copilot/seats"
        params = {"per_page": per_page, "page": page}
        response = requests.get(url, headers=self.headers, params=params, timeout=30)
        response.raise_for_status()
        return response.json()

    def get_copilot_seat_user(self, username: str) -> dict:
        """Get Copilot seat assignment details for a specific user."""
        url = f"{self.base_url}/orgs/{self.org}/copilot/seats/{username}"
        response = requests.get(url, headers=self.headers, timeout=30)
        response.raise_for_status()
        return response.json()

    def add_users_to_copilot(self, usernames: list) -> dict:
        """Add users to the Copilot subscription for an organization."""
        url = f"{self.base_url}/orgs/{self.org}/copilot/seats"
        data = {"users": usernames}
        response = requests.post(url, json=data, headers=self.headers, timeout=30)
        response.raise_for_status()
        return response.json()

    def remove_users_from_copilot(self, usernames: list) -> dict:
        """Remove users from the Copilot subscription for an organization."""
        url = f"{self.base_url}/orgs/{self.org}/copilot/seats"
        data = {"users": usernames}
        response = requests.delete(url, json=data, headers=self.headers, timeout=30)
        response.raise_for_status()
        return response.json()

    def add_teams_to_copilot(self, team_slugs: list) -> dict:
        """Add teams to the Copilot subscription for an organization."""
        url = f"{self.base_url}/orgs/{self.org}/copilot/seats/teams"
        data = {"teams": team_slugs}
        response = requests.post(url, json=data, headers=self.headers, timeout=30)
        response.raise_for_status()
        return response.json()

    def remove_teams_from_copilot(self, team_slugs: list) -> dict:
        """Remove teams from the Copilot subscription for an organization."""
        url = f"{self.base_url}/orgs/{self.org}/copilot/seats/teams"
        data = {"teams": team_slugs}
        response = requests.delete(url, json=data, headers=self.headers, timeout=30)
        response.raise_for_status()
        return response.json()
