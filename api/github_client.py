import requests


class GitHubClient:
    def __init__(self, token: str, base_url: str = "https://api.github.com"):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        })

    def create_repo(
        self,
        name: str,
        description: str = "",
        private: bool = False,
    ) -> requests.Response:
        payload = {
            "name": name,
            "description": description,
            "private": private,
            "auto_init": True,
        }
        return self.session.post(f"{self.base_url}/user/repos", json=payload)

    def get_repo(self, owner: str, repo: str) -> requests.Response:
        return self.session.get(f"{self.base_url}/repos/{owner}/{repo}")

    def update_repo(
        self,
        owner: str,
        repo: str,
        **fields,
    ) -> requests.Response:
        return self.session.patch(
            f"{self.base_url}/repos/{owner}/{repo}",
            json=fields,
        )

    def delete_repo(self, owner: str, repo: str) -> requests.Response:
        return self.session.delete(f"{self.base_url}/repos/{owner}/{repo}")

    def create_issue(
        self,
        owner: str,
        repo: str,
        title: str,
        body: str = "",
    ) -> requests.Response:
        payload = {"title": title, "body": body}
        return self.session.post(
            f"{self.base_url}/repos/{owner}/{repo}/issues",
            json=payload,
        )

    def search_repositories(
        self,
        query: str,
        per_page: int = 10,
    ) -> requests.Response:
        params = {"q": query, "per_page": per_page}
        return self.session.get(
            f"{self.base_url}/search/repositories",
            params=params,
        )

    def search_issues(
        self,
        query: str,
        per_page: int = 10,
    ) -> requests.Response:
        params = {"q": query, "per_page": per_page}
        return self.session.get(
            f"{self.base_url}/search/issues",
            params=params,
        )
