from dotenv import load_dotenv
load_dotenv()
from langchain_community.tools import tool
from langchain_tavily import TavilySearch
from rich import print
from langchain_tavily import TavilyExtract
from rich.markdown import Markdown
from rich.console import Console

console = Console()

#search

tavily_search = TavilySearch(max_results = 3)

@tool 
def web_search(query: str) -> str:
    """Useful for searching the web for recent and reliable information on a topic."""
    response = tavily_search.invoke({"query": query})
    out = []
    for r in response['results']: 
        out.append(
            f"Title: {r['title']}\n{r['url']}\nContent: {r['content']}\n"
        )
    return "\n ---- \n".join(out)


#reader

tavily_extract = TavilyExtract(
    extract_depth="basic",
    include_images=False,
    format="markdown"
)

def web_scrape(url: str) -> str:
    """Extract content from given webpages, uses TavilyExtract"""
    try:
        response = tavily_extract.invoke({"url": url})

        return "\n\n".join(
            result["raw_content"]
            for result in response["results"]
            if result.get("raw_content")
        )
    except Exception as e: 
        return f"Error in scraping url: {e}"


if __name__ == "__main__":
    print("Two tools to choose from: search and read.")