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
    console.print(f"[dim]  ↳ web_search([italic]{query}[/italic])[/dim]")
    response = tavily_search.invoke({"query": query})
    out = []
    for r in response['results']: 
        out.append(
            f"Title: {r['title']}\n{r['url']}\nContent: {r['content'][:200]}\n"
        )
    return "\n ---- \n".join(out)


#reader

tavily_extract = TavilyExtract(
    extract_depth="basic",
    include_images=False,
    format="markdown"
)
@tool
def web_scrape(
    urls: str | list[str] | None = None,
    url: str | list[str] | None = None,
) -> str:
    """Extract content from one or more webpage URLs using TavilyExtract."""
    target = urls if urls is not None else url
    if not target:
        return "Error in scraping url: please provide at least one URL."
    url_list = [target] if isinstance(target, str) else list(target)
    console.print(f"[dim]  ↳ web_scrape([italic]{url_list}[/italic])[/dim]")
    try:
        response = tavily_extract.invoke({"urls": url_list})

        content = "\n\n".join(
            result["raw_content"]
            for result in response["results"]
            if result.get("raw_content")
        )
        return content[:2000]
    except Exception as e: 
        return f"Error in scraping url: {e}"


if __name__ == "__main__":
    print("Two tools to choose from: search and read.")