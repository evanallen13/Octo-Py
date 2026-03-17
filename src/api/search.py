import requests

class Search:
    def __init__(self, token: str):
        self.base_url = "https://api.github.com/search"
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json"
        }

    def search_repositories(self, query: str, sort: str = "stars", order: str = "desc") -> dict:
        """Search for repositories based on a query."""
        url = f"{self.base_url}/repositories"
        params = {"q": query, "sort": sort, "order": order}
        response = requests.get(url, headers=self.headers, params=params, timeout=30)
        response.raise_for_status()
        return response.json()

    def search_code(self, query: str) -> dict:
        """Search for code snippets in public repositories."""
        url = f"{self.base_url}/code"
        params = {"q": query}
        response = requests.get(url, headers=self.headers, params=params, timeout=30)
        response.raise_for_status()
        return response.json()

    def search_issues(self, query: str, sort: str = "created", order: str = "desc") -> dict:
        """Search for issues and pull requests."""
        url = f"{self.base_url}/issues"
        params = {"q": query, "sort": sort, "order": order}
        response = requests.get(url, headers=self.headers, params=params, timeout=30)
        response.raise_for_status()
        return response.json()

    def search_commits(self, query: str) -> dict:
        """Search for commits across repositories."""
        url = f"{self.base_url}/commits"
        params = {"q": query}
        response = requests.get(url, headers=self.headers, params=params, timeout=30)
        response.raise_for_status()
        return response.json()

    def search_users(self, query: str) -> dict:
        """Search for GitHub users."""
        url = f"{self.base_url}/users"
        params = {"q": query}
        response = requests.get(url, headers=self.headers, params=params, timeout=30)
        response.raise_for_status()
        return response.json()
