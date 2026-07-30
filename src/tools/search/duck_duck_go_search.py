from langchain_core.tools import tool
from src.monitoring.logger import get_logger
from src.services.duckduckgo_search_service import DuckDuckGoService


logger = get_logger(__file__)

_service = DuckDuckGoService()



@tool
async def duck_duck_go_search(query: str):
    """
    Search the public web for general information.

    Use this tool for broad or exploratory web searches when a quick overview
    or additional context is needed. Prefer this tool when source citations
    are not required.

    Args:
        query: The search query.

    Returns:
        A plain-text summary of relevant web search results.
    """

    logger.info('Duck Duck Go Search Invoked')
    result = await _service.search(query)

    logger.info('Duck Duck Go Search Completed')


    return result