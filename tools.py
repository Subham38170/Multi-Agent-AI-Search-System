from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from tavily import TavilyClient
from rich import print
import os
load_dotenv()

tavily = TavilyClient(
    api_key=os.getenv('TAVILY_API_KEY')
)


@tool
def web_seach(query: str) -> str:
    '''Search the web for recent and reliable information on a topic. Return Titles, URLs and snippets.'''
    

    results = tavily.search(query=query,max_results=5)

    return results



print(web_seach.invoke('Give me todays news of India with date'))
