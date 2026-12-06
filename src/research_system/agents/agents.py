from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from research_system.tools.web_tools import web_scrape,web_search
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from rich import print
from rich.console import Console
from rich.markdown import Markdown

parser = StrOutputParser()

def format(text): 
    return Markdown(text)

console = Console()

llm = init_chat_model(model = "openai/gpt-oss-20b",model_provider = "groq",temperature=0,max_retries=4)

def build_search_agent(): 
    return create_agent(model= llm,tools = [web_search],system_prompt="""
        You are a web research assistant. Always use the web_search tool once to gather information.
        Keep your response concise (bullet points only) and include the exact full URLs (https://...) returned by web_search.
    """

    )

def build_reader_agent():
    return create_agent(model = llm, tools = [web_scrape])

writer_prompt = ChatPromptTemplate.from_messages([
    ("system","You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", """Write a detailed research report on the topic below.

    Topic: {topic}

    Research Gathered:
    {research}

    Structure the report as:
    - Introduction
    - Key Findings (minimum 3 well-explained points)
    - Conclusion
    - Sources (list all URLs found in the research)

    Be detailed, factual and professional.""")
])

writer_chain = writer_prompt | llm | parser 

#critic_chain
critic_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a harsh academic critic. Find flaws, unsubstantiated claims, and weak reasoning in research."),
    ("human", """You are reviewing a research report. Your job is to be extremely critical and find ALL flaws.

Report to critique:
{report}

Specific things to check for:
1. Are there at least 3 distinct key findings?
2. Are the findings properly explained with evidence?
3. Is the conclusion supported by the findings?
4. Are sources cited correctly?
5. Are there any unsupported claims or logical gaps?
6. Is the writing clear and professional?

Respond in this exact format: 
Score: X/10
Strengths: [List all strengths, be specific]
Weaknesses: [List all weaknesses, be specific]
Overall Comments: [Detailed paragraph of overall assessment]""")
])

critic_chain = critic_prompt | llm | parser


