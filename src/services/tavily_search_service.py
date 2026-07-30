from src.monitoring.logger import get_logger
from langchain_tavily import TavilySearch
from src.config.settings import settings

logger = get_logger(__name__)


class TavilySearchService:
    """
    Web search service backed by Tavily.

    This service encapsulates the Tavily client and converts the raw API
    response into a format suitable for downstream LLM consumption.
    """
    def __init__(self,max_results: int = 5):
        self.__tavily_search_client = TavilySearch(
               max_results=5,
               topic="general",
               tavily_api_key = settings.TAVILY_API_KEY.get_secret_value()
        )

    async def search(self,query):
        """
        Execute a Tavily web search.

        Args:
            query: User search query.

        Returns:
            A formatted text representation of the top search results.
        """

        logger.info('Tavily search started | query %s',query)
        try:
            response = await self.__tavily_search_client.ainvoke(
                {
                    'query' : query
                }
            )
            return self.__format_search_results(response['results'])
        except Exception as e:
            logger.error('Tavily search failed |%s',e)
        else:
            logger.info('Sucessfully recieved response from Tavily Search Tool')
    

    def __format_search_results(self,results: list[dict]):
        """
        Convert Tavily search results into a structured text block.

        The formatted output is intentionally optimized for LLM context
        rather than for end-user display.
        """
        context = ''
        for i, result in enumerate(results,start=1):
            context += f"Source {i} \nTitle: {result['title']}\nURL:{result['url']}\nContent:{result['content']}\n"

        return context