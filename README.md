# Multi-Agent Research System

A multi-agent research pipeline built with **LangChain**, **LangGraph**, **Groq**, and **Tavily** that searches the web, scrapes relevant sources, drafts a structured research report, and critiques it in the terminal using **Rich**.

## Pipeline

1. **Search Agent** — Uses `TavilySearch` (`web_search`) to gather recent information and source URLs on a topic.
2. **Reader Agent** — Picks the most relevant URL from the search results and scrapes deeper content using `TavilyExtract` (`web_scrape`).
3. **Writer Agent** — Synthesizes the search results and scraped content into a structured report (Introduction, Key Findings, Conclusion, Sources).
4. **Critic Agent** — Reviews the generated report for unsupported claims, logical gaps, and citation quality, returning a score and detailed feedback.

## Project Structure

```text
src/research_system/
├── __init__.py
├── main.py              # Pipeline orchestration & Rich terminal UI
├── agents/
│   ├── __init__.py
│   └── agents.py        # Search/Reader agents and Writer/Critic chains
└── tools/
    ├── __init__.py
    └── web_tools.py     # TavilySearch & TavilyExtract tools
```

## Setup

### Prerequisites
- Python `>=3.13`
- [`uv`](https://docs.astral.sh/uv/)
- API keys for **Groq** and **Tavily**

### Installation

1. Clone the repository and install dependencies:
   ```sh
   git clone https://github.com/WorkingOnIT17/research_system_agents.git
   cd research_system_agents
   uv sync
   ```

2. Create a `.env` file in the project root:
   ```env
   GROQ_API_KEY=your_groq_api_key
   TAVILY_API_KEY=your_tavily_api_key
   ```

## Usage

Run the pipeline from the project root:

```sh
uv run python -m research_system.main
```

Enter a research topic when prompted, and each agent's progress and output will be displayed in the terminal.
