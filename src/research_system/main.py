import time
from typing import Dict

from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.prompt import Prompt

from research_system.agents import (
    build_reader_agent,
    build_search_agent,
    critic_chain,
    writer_chain,
)

console = Console()


def run_research_pipeline(topic: str) -> Dict:
    state: Dict = {}

    # Step 1: Search Agent
    console.rule("[bold cyan]Step 1/4 · Search Agent[/bold cyan]")
    search_agent = build_search_agent()
    with console.status("[cyan]Searching the web...[/cyan]"):
        search_res = search_agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": f"Find recent, reliable and detailed information about: {topic}",
                    }
                ]
            },
        )
    state["search_results"] = search_res["messages"][-1].content
    console.print(
        Panel(
            Markdown(state["search_results"]),
            title="[bold cyan]Search Results[/bold cyan]",
            border_style="cyan",
        )
    )

    # Step 2: Reader Agent
    console.rule("[bold blue]Step 2/4 · Reader Agent[/bold blue]")
    reader_agent = build_reader_agent()
    with console.status("[blue]Picking best URL and scraping...[/blue]"):
        reader_results = reader_agent.invoke(
            {
                "messages": [
                    (
                        "user",
                        f"Based on the following search results about '{topic}', "
                        f"pick the most relevant URL and scrape it for deeper content.\n\n"
                        f"Search results: {state['search_results']}",
                    )
                ]
            },
        )
    state["scraped_content"] = reader_results["messages"][-1].content
    console.print(
        Panel(
            Markdown(state["scraped_content"]),
            title="[bold blue]Scraped Content[/bold blue]",
            border_style="blue",
        )
    )

    research_combined = (
        f"SEARCH RESULTS:\n{state['search_results'][:2000]}\n\n"
        f"SCRAPED CONTENT:\n{state['scraped_content'][:2000]}"
    )

    with console.status("[dim]Waiting 15s for Groq TPM window...[/dim]"):
        time.sleep(15)

    # Step 3: Writer Agent
    console.rule("[bold green]Step 3/4 · Writer Agent[/bold green]")
    with console.status("[green]Writing research report...[/green]"):
        state["report"] = writer_chain.invoke(
            {
                "topic": topic,
                "research": research_combined,
            }
        )
    console.print(
        Panel(
            Markdown(state["report"]),
            title="[bold green]Final Report[/bold green]",
            border_style="green",
        )
    )

    with console.status("[dim]Waiting 15s for Groq TPM window...[/dim]"):
        time.sleep(15)

    # Step 4: Critic Agent
    console.rule("[bold yellow]Step 4/4 · Critic Agent[/bold yellow]")
    with console.status("[yellow]Reviewing report...[/yellow]"):
        state["feedback"] = critic_chain.invoke(
            {
                "report": state["report"][:3000],
            }
        )
    console.print(
        Panel(
            Markdown(state["feedback"]),
            title="[bold yellow]Critic Review[/bold yellow]",
            border_style="yellow",
        )
    )

    return state


if __name__ == "__main__":
    topic = Prompt.ask("[bold magenta]Enter a research topic[/bold magenta]")
    run_research_pipeline(topic)
