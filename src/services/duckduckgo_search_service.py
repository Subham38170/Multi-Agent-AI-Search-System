from langchain_community.tools import DuckDuckGoSearchRun
from src.monitoring.logger import get_logger


logger = get_logger(__name__)

class DuckDuckGoService:
    """
    Service responsible for performing web searches using DuckDuckGo.
    """
    def __init__(self) -> None:
        self.__search_tool = DuckDuckGoSearchRun()



    async def search(self,query: str):
        """
        Executes an internet search.

        Args:
            query: User search query.

        Returns:
            Search results as plain text.
        """
        logger.info('Duck Duck Go Search started | Query : %s',query)
        try:
            response = await self.__search_tool.ainvoke(query)


            return response
        except Exception as e:
            logger.error('Duck Duck Go Search failed | %s',query)
        else:
            logger.info('Sucessfully recieved response from Duck Duck Go Search Tool')

