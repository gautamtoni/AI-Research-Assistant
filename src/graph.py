
import re

from langgraph.graph import StateGraph, START, END

from src.state import ResearchState
from src.crew import run_research_crew
from src.tools import search_web
from src.config import MAX_RETRIES


def plan_node(state: ResearchState):

    topic = state["topic"].strip()

    questions = [
        f"What is {topic} and what are its core concepts?",
        f"What are the latest developments in {topic}?",
        f"What are the applications, benefits and limitations of {topic}?"
    ]

    return {
        "research_questions": questions,
        "status": "Planning complete"
    }


def research_node(state: ResearchState):

    try:
        topic = state["topic"]

        questions = state.get("research_questions", [])

        # Tavily search happens outside CrewAI tool calling.
        search_results = []

        for question in questions[:2]:
            result = search_web(f"{topic}: {question}")
            search_results.append(
                f"SEARCH QUERY: {question}\n{result}"
            )

        combined_results = "\n\n".join(search_results)

        report = run_research_crew(
            topic=topic,
            audience=state.get(
                "audience",
                "General technical audience"
            ),
            depth=state.get("research_depth", "Detailed"),
            questions=questions,
            search_results=combined_results,
            feedback=state.get("quality_feedback", "")
        )

        return {
            "report": report,
            "search_results": combined_results,
            "status": "Research completed",
            "error": None
        }

    except Exception as exc:

        return {
            "error": str(exc),
            "status": "Research failed"
        }


def quality_node(state: ResearchState):

    report = state.get("report", "")

    urls = re.findall(
        r'https?://[^\s\])>]+',
        report
    )

    has_sources_section = bool(
        re.search(r'(?im)^#{0,3}\s*Sources\s*$', report)
    )

    has_urls = len(set(urls)) >= 1

    ok = (
        bool(report)
        and has_sources_section
        and has_urls
        and not state.get("error")
    )

    feedback = ""

    if not has_sources_section:
        feedback += "Add a Sources section. "

    if not has_urls:
        feedback += "Include source URLs from web research. "

    return {
        "quality_ok": ok,
        "quality_feedback": feedback,
        "status": (
            "Quality check passed"
            if ok
            else "Report needs improvement"
        )
    }
 v

def route_after_quality(state: ResearchState):

    if state.get("quality_ok"):
        return "done"

    retries = state.get("retry_count", 0)

    if retries < MAX_RETRIES and not state.get("error"):
        return "retry"

    return "done"


def retry_node(state: ResearchState):

    return {
        "retry_count": state.get("retry_count", 0) + 1
    }


def build_graph():

    graph = StateGraph(ResearchState)

    graph.add_node("plan", plan_node)
    graph.add_node("research", research_node)
    graph.add_node("quality", quality_node)
    graph.add_node("retry", retry_node)

    graph.add_edge(START, "plan")
    graph.add_edge("plan", "research")
    graph.add_edge("research", "quality")

    graph.add_conditional_edges(
        "quality",
        route_after_quality,
        {
            "retry": "retry",
            "done": END
        }
    )

    graph.add_edge("retry", "research")

    return graph.compile()


research_graph = build_graph()


def run_graph(
    topic,
    audience="General technical audience",
    depth="Detailed"
):

    initial_state = {
        "topic": topic,
        "audience": audience,
        "research_depth": depth,
        "retry_count": 0,
        "quality_ok": False,
        "quality_feedback": "",
        "status": "Started",
        "error": None
    }

    return research_graph.invoke(initial_state)
