import unittest
from unittest.mock import patch
import requests
import sys
import os

# Add the project directory to the sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from api.compare_two_commits import CompareCommits

class TestCompareCommits(unittest.TestCase):
    def setUp(self):
        self.token = os.getenv('GITHUB_TOKEN')
        self.owner = os.getenv('GITHUB_ORG')
        self.repo = os.getenv('GITHUB_REPO', 'test_repo')
        self.base_commit = "base_commit"
        self.head_commit = "head_commit"
        self.compare = CompareCommits(self.token, self.owner)

    @patch('api.compare_two_commits.requests.get')
    def test_compare_commits_success(self, mock_get):
        mock_get.return_value.json.return_value = {"files": "changed_files"}
        response = self.compare.compare_commits(self.repo, self.base_commit, self.head_commit)
        self.assertEqual(response, {"files": "changed_files"})

    @patch('api.compare_two_commits.requests.get')
    def test_compare_commits_http_error(self, mock_get):
        mock_get.return_value.raise_for_status.side_effect = requests.exceptions.HTTPError("404 Not Found")
        with self.assertRaises(requests.exceptions.HTTPError):
            self.compare.compare_commits(self.repo, self.base_commit, self.head_commit)

if __name__ == '__main__':
    unittest.main()
