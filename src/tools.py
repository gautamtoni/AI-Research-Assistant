
import requests
from src.config import TAVILY_API_KEY, MAX_RESEARCH_RESULTS


def search_web(query: str) -> str:
    """Search Tavily and return source titles, URLs and evidence."""

    if not TAVILY_API_KEY:
        return "Web search unavailable: TAVILY_API_KEY is missing."

    try:
        response = requests.post(
            "https://api.tavily.com/search",
            json={
                "api_key": TAVILY_API_KEY,
                "query": query,
                "search_depth": "basic",
                "max_results": MAX_RESEARCH_RESULTS,
                "include_answer": False,
                "include_raw_content": False,
            },
            timeout=30,
        )

        response.raise_for_status()
        results = response.json().get("results", [])

        if not results:
            return f"No search results found for: {query}"

        formatted = []

        for item in results:
            title = item.get("title", "Untitled")
            url = item.get("url", "")
            content = item.get("content", "")[:800]

            if not url.startswith("https://"):
                continue

            formatted.append(
                f"TITLE: {title}\n"
                f"URL: {url}\n"
                f"CONTENT: {content}"
            )

        if not formatted:
            return "No HTTPS source URLs found."

        return "\n\n".join(formatted)

    except requests.RequestException as exc:
        return f"Web search failed: {exc}"
