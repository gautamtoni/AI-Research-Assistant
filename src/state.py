
from typing import TypedDict, Optional, List


class ResearchState(TypedDict, total=False):

    topic: str
    audience: str
    research_depth: str

    research_questions: List[str]
    search_results: str

    report: str

    retry_count: int
    quality_ok: bool
    quality_feedback: str

    status: str
    error: Optional[str]
