from langchain_core.tools import tool
from src.monitoring.logger import get_logger
from src.services.wikipedia_search_service import WikipediaSearchService

logger =  get_logger(__file__)

_service = WikipediaSearchService()


@tool
async def wikipedia_search(query: str):
    """
    Search Wikipedia for encyclopedic and factual information.

    Use this tool when the query is about well-established topics such as
    people, places, historical events, scientific concepts, organizations,
    or general knowledge. Prefer this tool when concise background
    information is sufficient and recent web data is not required.

    Args:
        query: The search query.

    Returns:
        Relevant information from Wikipedia articles.
    """
    logger.info('Wikipedia search tool invoked')

    result = await _service.search(query)    


    logger.info('Wikipedia search completed')

    return result