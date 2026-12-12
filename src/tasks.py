
from crewai import Task


def build_tasks(
    agents,
    topic,
    audience,
    depth,
    questions,
    feedback="",
    search_results=""
):

    planner, researcher, analyst, fact_checker, writer = agents

    plan_task = Task(
        description=(
            f"Topic: {topic}\n"
            f"Audience: {audience}\n"
            "Create exactly 3 focused research questions. "
            "Keep the plan under 100 words."
        ),
        expected_output="Three focused research questions.",
        agent=planner
    )

    research_task = Task(
        description=(
            f"Research topic: {topic}\n"
            f"Research questions: {questions}\n\n"
            "Use the following web search results:\n"
            f"{search_results}\n\n"
            "Summarize the relevant evidence.\n"
            "Preserve exact source titles and original URLs.\n"
            "Do not invent URLs or facts.\n"
            "Include a Sources section with the available URLs."
        ),
        expected_output=(
            "Research findings with source titles and original URLs."
        ),
        agent=researcher,
        context=[plan_task]
    )

    analysis_task = Task(
        description=(
            f"Analyze the research about: {topic}\n"
            "Identify 3 key findings, benefits, risks and limitations.\n"
            "Use only supplied research evidence.\n"
            "Keep output under 200 words."
        ),
        expected_output="Short research analysis.",
        agent=analyst,
        context=[research_task]
    )

    check_task = Task(
        description=(
            "Review the research and analysis.\n"
            "Identify unsupported claims and important uncertainties.\n"
            "Suggest corrections where necessary.\n"
            "Do not perform citation number verification.\n"
            "Keep output under 120 words."
        ),
        expected_output="Short review with important corrections.",
        agent=fact_checker,
        context=[research_task, analysis_task]
    )

    write_task = Task(
        description=(
            f"Write a research report about: {topic}\n"
            f"Audience: {audience}\n"
            f"Depth: {depth}\n\n"
            "Use the supplied research, analysis and review.\n"
            "Include these sections:\n"
            "1. Executive Summary\n"
            "2. Key Findings\n"
            "3. Analysis\n"
            "4. Risks and Limitations\n"
            "5. Conclusion\n"
            "6. Sources\n\n"
            "Use concise Markdown.\n"
            "In Sources, include exact source titles and URLs "
            "from the supplied web search results.\n"
            "Display each URL as a clickable Markdown link.\n"
            "Never invent or modify source URLs.\n"
            "Do not perform citation number verification.\n"
            f"Additional feedback: {feedback}"
        ),
        expected_output=(
            "A complete Markdown research report with clickable source links."
        ),
        agent=writer,
        context=[research_task, analysis_task, check_task]
    )

    return [
        plan_task,
        research_task,
        analysis_task,
        check_task,
        write_task
    ]
