import streamlit as st
from pathlib import Path
from datetime import datetime
from src.config import validate_config
from src.graph import run_graph

st.set_page_config(page_title="AI Research Assistant", page_icon="🔎", layout="wide")
st.title("🔎 Multi-Agent AI Research Assistant")
st.caption("CrewAI multi-agent research + LangGraph workflow orchestration")

with st.sidebar:
    st.subheader("Research settings")
    audience = st.selectbox("Audience", ["General technical audience", "Students", "Researchers", "Business leaders"])
    depth = st.selectbox("Report depth", ["Brief", "Detailed", "Comprehensive"], index=1)
    st.info("Configure API keys in your .env file before running research.")

topic = st.text_area(
    "What would you like to research?",
    placeholder="Example: How are agentic AI systems being used in healthcare?",
    height=110
)

if st.button("Start Research", type="primary", disabled=not topic.strip()):
    try:
        validate_config()
        with st.spinner("Agents are researching, analyzing, checking evidence, and writing..."):
            result = run_graph(topic.strip(), audience, depth)

        if result.get("error"):
            st.error(result["error"])
        else:
            report = result.get("report", "")
            st.success(result.get("status", "Completed"))
            st.caption(result.get("quality_feedback", ""))
            st.markdown(report)
            Path("reports").mkdir(exist_ok=True)
            filename = "research_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".md"
            Path("reports", filename).write_text(report, encoding="utf-8")
            st.download_button(
                "Download Markdown report",
                data=report,
                file_name=filename,
                mime="text/markdown"
            )
    except Exception as exc:
        st.error(f"Project error: {exc}")
        st.info("Check that your .env file contains valid LLM and Tavily API keys.")
