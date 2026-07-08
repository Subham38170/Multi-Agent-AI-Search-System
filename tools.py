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
def web_search(query: str) -> str:
    '''Search the web for recent and reliable information on a topic. Return Titles, URLs and snippets.'''
    

    results = tavily.search(query=query,max_results=5)

    out = []
    for r in results['results']:
        out.append(
            f"Title : {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\n"
        )
    return '\n\n'.join(out)


@tool
def scrape_web_url(url: str)-> str:
    '''Scrape and return clearn text content from a given URL for deeper reading.'''
    try:

        resp = requests.get(
            url=url,
            timeout=8,
            headers={
                 "User-Agent": (
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/138.0.0.0 Safari/537.36"
                )
            }
        )
        resp.raise_for_status() # Raise an exception for HTTP errors (404, 500, etc.)
        soup = BeautifulSoup(resp.text,'html.parser')

        for tag in soup(['script','style','nav','footer']):
            tag.decompose()
        return soup.get_text(separator=' ',strip=True)[:3000]
        
    except Exception as e:
        return f'Could not scrape URL : {str(e)}'


#print(scrape_web_url.invoke('https://github.com/Subham38170/Medibot'))



# {                                                 
#     'query': 'Give me todays news of India with date',
#     'follow_up_questions': None,
#     'answer': None,
#     'images': [],
#     'results': [
#         {
#             'url': 'https://www.indiatoday.in',
#             'title': 'India Today: Latest News, Breaking News Today - Entertainment ...',
#             'content': 'Monsoon Tracker Live Updates: Heavy monsoon showers swept across 
# several parts of the country on Sunday (July 5, 2026), with Mumbai witnessing severe 
# disruption',
#             'score': 0.6255073,
#             'raw_content': None
#         },
#         {
#             'url': 'https://www.business-standard.com/india-news',
#             'title': "India News: Today's Breaking News & Latest Updates From India",
#             'content': 'India News · Donation probe: Ayodhya Ram temple trust accepts Rai, 
# Mishra resignations · Heavy rains disrupt transport, business across Mumbai Metropolitan 
# Region.',
#             'score': 0.5479727,
#             'raw_content': None
#         },
#         {
#             'url': 'https://indianexpress.com',
#             'title': 'The Indian Express: Latest News Today, Breaking News, India News ...',
#             'content': "Ram Temple 'theft' row: Trust accepts chief Champat Rai's 
# resignation at key meeting · Rs 7,000-crore Mumbai-Pune Expressway section crumbled in just 
# 9 weeks.",
#             'score': 0.48572227,
#             'raw_content': None
#         },
#         {
#             'url': 'https://www.thehindu.com/news/national',
#             'title': 'India Latest News: Top National Headlines Today ... - The Hindu',
#             'content': "Record-breaking rain in Mumbai, Palghar and Raigad; 13 killed in 
# last 3-4 days: Maharashtra Minister | Monsoon LIVE updates · 'MSMEs being strangled': Rahul 
# puts",
#             'score': 0.43784812,
#             'raw_content': None
#         },
#         {
#             'url': 'https://www.ndtv.com',
#             'title': "NDTV.com: Get Latest News, India News, Breaking News, Today's ...",
#             'content': "Tech Layoffs In 1st Half Of 2026 Outpace Entire 2025, India 
# Second-Worst Hit · PF Over ₹1,800 Optional: Why It's Hard to Ignore 8.25% Returns · Why 
# Delhi's New EV",
#             'score': 0.41392776,
#             'raw_content': None
#         }
#     ],
#     'response_time': 0.96,
#     'request_id': '5c5a2857-9c92-4a41-ab92-ffdf44720c94'
# }