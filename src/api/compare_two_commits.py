import requests

class CompareCommits:
    def __init__(self, token: str, org: str):
        self.base_url = "https://api.github.com"
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json"
        }
        self.org = org

    def compare_commits(self, repo: str, base_commit: str, head_commit: str) -> dict:
        """Compare two commits and return the changes between them."""
        url = f"{self.base_url}/repos/{self.org}/{repo}/compare/{base_commit}...{head_commit}"
        response = requests.get(url, headers=self.headers, timeout=30)
        response.raise_for_status()
        return response.json()
