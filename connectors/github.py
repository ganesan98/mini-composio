import requests
from connectors.base import BaseConnector


class GithubConnector(BaseConnector):

    def __init__(self):

        self.actions = {
            "list_repos": self.list_repos,
            "get_user": self.get_user,
            "repo_count": self.repo_count
        }

    def execute(self, action, **kwargs):

        if action not in self.actions:
            raise ValueError(
                f"Unknown action: {action}"
            )

        return self.actions[action](**kwargs)

    def list_repos(self, username=None, **kwargs):

        url = f"https://api.github.com/users/{username}/repos"

        response = requests.get(url)

        if response.status_code != 200:
            raise ValueError(
                f"GitHub API Error: {response.status_code}"
            )

        repos = response.json()

        return [
            repo["name"]
            for repo in repos
        ]
    
    def get_user(self, username=None, **kwargs):

        url = f"https://api.github.com/users/{username}"

        response = requests.get(url)

        if response.status_code != 200:
            raise ValueError(
                f"GitHub API Error: {response.status_code}"
            )

        user = response.json()

        return {
            "login": user["login"],
            "name": user["name"],
            "public_repos": user["public_repos"],
            "followers": user["followers"],
            "following": user["following"]
        }
    
    def repo_count(self, username=None, **kwargs):

        repos = self.list_repos(
            username=username
        )

        return len(repos)