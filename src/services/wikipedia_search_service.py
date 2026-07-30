from langchain_community.tools.wikipedia.tool import WikipediaQueryRun
from langchain_community.utilities.wikipedia import WikipediaAPIWrapper
from src.monitoring.logger import get_logger

logger = get_logger(__file__)



class WikipediaSearchService:
    """
    Wikipedia search service.

    This service wraps the LangChain Wikipedia tool and retrieves
    concise encyclopedic information for a given query, returning
    it in a format suitable for downstream LLM consumption.
    """
    def __init__(self,doc_content_chars_max:int = 3000) :
        self.__wikipedia_client = WikipediaQueryRun(
            api_wrapper= WikipediaAPIWrapper(
                doc_content_chars_max=doc_content_chars_max
            )
        )

    async def search(self,query: str):
        """
    Execute a Wikipedia search.

    Args:
        query: User search query.

    Returns:
        A textual summary of the most relevant Wikipedia article(s).
    """
        logger.info('Tavily search started | query %s',query)
        try:
            response = await self.__wikipedia_client.ainvoke(query)

            return response

        except Exception as e:
            logger.error('Wikipedia search failed |%s',e)
        else:
            logger.info('Sucessfully recieved response from WikipediaSearch Tool')

        