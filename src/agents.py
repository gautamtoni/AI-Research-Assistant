
from crewai import LLM, Agent
from src.config import LLM_MODEL, GROQ_API_KEY


def get_llm():
    return LLM(
        model=LLM_MODEL,
        api_key=GROQ_API_KEY,
        temperature=0.2
    )


def create_agents():

    llm = get_llm()

    planner = Agent(
        role="Research Planner",
        goal="Create 3 focused research questions.",
        backstory="You are a concise research planning specialist.",
        llm=llm,
        verbose=False,
        allow_delegation=False,
        max_iter=1
    )

    researcher = Agent(
        role="Research Analyst",
        goal="Organize supplied web search results into useful research evidence.",
        backstory=(
            "You analyze web search results carefully. "
            "You preserve original source titles and URLs. "
            "You never invent sources."
        ),
        llm=llm,
        verbose=False,
        allow_delegation=False,
        max_iter=1
    )

    analyst = Agent(
        role="Research Analyst",
        goal="Identify important findings, benefits and limitations.",
        backstory="You analyze evidence and explain technical concepts clearly.",
        llm=llm,
        verbose=False,
        allow_delegation=False,
        max_iter=1
    )

    fact_checker = Agent(
        role="Fact Checker",
        goal="Identify unsupported claims and important uncertainties.",
        backstory="You carefully review research and flag uncertain information.",
        llm=llm,
        verbose=False,
        allow_delegation=False,
        max_iter=1
    )

    writer = Agent(
        role="Report Writer",
        goal="Write a clear and concise research report.",
        backstory="You write professional Markdown research reports.",
        llm=llm,
        verbose=False,
        allow_delegation=False,
        max_iter=1
    )

    return planner, researcher, analyst, fact_checker, writer
  
