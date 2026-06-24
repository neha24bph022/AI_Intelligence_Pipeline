from github import Github
import os


class GithubMetrics:


    def __init__(self):

        token = os.getenv("GITHUB_TOKEN")

        if token:
            self.github = Github(token)

        else:
            self.github = Github()



    def get_stars(self, repo_url):

        try:

            if not repo_url:
                return 0


            parts = repo_url.split("github.com/")[1]

            repo = self.github.get_repo(parts)


            return repo.stargazers_count


        except Exception:

            return 0