import os
from github import Auth
from github import GithubIntegration
# From src
from src.api.copilot import Copilot
from src.api.rulesets import Rulesets
from src.api.custom_properties import CustomProperties
from src.api.search import Search
from src.api.compare_two_commits import CompareCommits

class OctoPy(Copilot, Rulesets, CustomProperties, Search, CompareCommits):
    def __init__(self, 
                token: str, 
                org: str, 
                enterprise: str = None,
                app_id: str = None,
                key_path: str = None):
        self.base_url = "https://api.github.com"
        self.org = org
        self.enterprise = enterprise
        self.app_id = app_id
        self.key_path = key_path or os.path.normpath(os.path.expanduser('./app_key.pem'))
        
        if token is None and app_id is not None:
            token = self.create_token()
            
        self.token = token
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json"
        }
        
    def create_token(self) -> str:
        with open(self.key_path, 'r') as cert_file:
            app_key = cert_file.read()

        auth = Auth.AppAuth(self.app_id, app_key)
        gi = GithubIntegration(self.app_id, app_key)
        installations = gi.get_installations()

        installation_id = installations[0].id
        token = gi.get_access_token(installation_id).token
        
        return token