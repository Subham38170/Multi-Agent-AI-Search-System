from langchain.tools import tool
from src.monitoring.logger import get_logger
from src.services.tavily_search_service import TavilySearchService

logger = get_logger(__name__)

_service = TavilySearchService()

@tool
async def tavily_search(query: str):
    """
    Search the web for reliable and up-to-date information.

    Use this tool when the query requires recent information, technical
    documentation, fact-checking, or trustworthy web sources. Prefer this
    tool when source quality and relevance are important.

    Args:
        query: The search query.

    Returns:
        Relevant information from web sources.
    """

    logger.info('Tavily search tool invoked')

    result =await _service.search(query)    


    logger.info('Tavily search completed')

    return result

