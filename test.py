from src.tools.search.tavily_search import tavily_search
from src.tools.search.duck_duck_go_search import duck_duck_go_search
from src.tools.search.wiki_pedia_search_tool import wikipedia_search
import asyncio
from langchain_tavily import TavilySearch
from dotenv import load_dotenv
import os
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.tools.wikipedia.tool import WikipediaQueryRun
from src.services.wikipedia_search_service import WikipediaSearchService
from src.tools.search.github_search_tool import github_search
load_dotenv()


from langchain_community.tools.arxiv.tool import ArxivQueryRun

ar = ArxivQueryRun()

print(ar.invoke('Cloud Computing'))

# async def main():
#     result =  await github_search.ainvoke('Cloud computing')
#     print(result)



# if __name__ == '__main__':
#     asyncio.run(main())




# search = DuckDuckGoSearchRun()
# print(search.invoke('What is cloud computing?'))