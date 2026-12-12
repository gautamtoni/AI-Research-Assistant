import argparse
from pathlib import Path
from datetime import datetime
from src.config import validate_config
from src.graph import run_graph

def main():
    parser = argparse.ArgumentParser(description="CrewAI + LangGraph Research Assistant")
    parser.add_argument("--topic", required=True, help="Research topic")
    parser.add_argument("--audience", default="General technical audience")
    parser.add_argument("--depth", default="Detailed", choices=["Brief", "Detailed", "Comprehensive"])
    args = parser.parse_args()

    validate_config()
    result = run_graph(args.topic, args.audience, args.depth)

    if result.get("error"):
        raise RuntimeError(result["error"])

    report = result.get("report", "No report generated.")
    Path("reports").mkdir(exist_ok=True)
    filename = "reports/research_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".md"
    Path(filename).write_text(report, encoding="utf-8")
    print(f"\nStatus: {result.get('status')}")
    print(f"Quality check: {result.get('quality_feedback')}")
    print(f"Report saved to: {filename}")

if __name__ == "__main__":
    main()
