
from crewai import Crew, Process
from src.agents import create_agents
from src.tasks import build_tasks


def run_research_crew(
    topic,
    audience,
    depth,
    questions,
    search_results,
    feedback=""
):

    agents = create_agents()

    tasks = build_tasks(
        agents=agents,
        topic=topic,
        audience=audience,
        depth=depth,
        questions=questions,
        feedback=feedback,
        search_results=search_results
    )

    crew = Crew(
        agents=list(agents),
        tasks=tasks,
        process=Process.sequential,
        verbose=False
    )

    result = crew.kickoff()

    return result.raw if hasattr(result, "raw") else str(result)
