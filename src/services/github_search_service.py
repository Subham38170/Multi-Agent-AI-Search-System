from src.monitoring.logger import get_logger
from src.config.settings import settings
from github import Github

logger = get_logger(__name__)


class GithubSearchService:
    """
    GitHub search service backed by PyGithub.

    This service encapsulates the GitHub API client and retrieves repository
    information such as metadata, README content, contributors, issues, and
    development activity in a format suitable for downstream LLM consumption.
    """
    def __init__(self):
        self.__github_search_client = Github()



    async def search_repositories(self, query: str):
        """
        Search GitHub repositories based on a user query.

        Args:
            query: Repository search query.

        Returns:
            A formatted text representation of relevant GitHub repositories.
        """

        logger.info(
            "GitHub repository search started | query=%s",
            query
        )

        try:
            repositories = self.__github_search_client.search_repositories(
                query=query,
                sort="stars",
                order="desc"
            )

            return self.__format_repository_results(repositories)

        except Exception as e:
            logger.error(
                "GitHub repository search failed | %s",
                e
            )


    def __format_repository_results(self, repositories):
        """
        Convert GitHub repository objects into a structured text block.

        The formatted output is optimized for LLM context rather than
        direct end-user presentation. It includes repository metadata
        useful for research and analysis.
        """

        context = ""

        for i, repo in enumerate(repositories[:5], start=1):
            context += (
                f"Repository {i}\n"
                f"Name: {repo.full_name}\n"
                f"Description: {repo.description}\n"
                f"Stars: {repo.stargazers_count}\n"
                f"Forks: {repo.forks_count}\n"
                f"Language: {repo.language}\n"
                f"URL: {repo.html_url}\n\n"
            )

        return context