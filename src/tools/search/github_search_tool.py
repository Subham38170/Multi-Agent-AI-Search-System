from langchain.tools import tool
from src.monitoring.logger import get_logger
from src.services.github_search_service import GithubSearchService

logger = get_logger(__name__)

_service = GithubSearchService()


@tool
async def github_search(query: str):
    """
    Search GitHub repositories and projects for software-related information.

    Use this tool when the query requires information about open-source
    projects, libraries, frameworks, repository activity, implementation
    examples, or developer adoption. Prefer this tool when analyzing
    software projects, comparing technologies, or finding existing
    codebases and community-supported solutions.

    Args:
        query: The GitHub repository or project search query.

    Returns:
        Relevant information about GitHub repositories including metadata,
        descriptions, popularity, and project details.
    """

    logger.info('GitHub search tool invoked')

    result = await _service.search_repositories(query)

    logger.info('GitHub search completed')

    return result