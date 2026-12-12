# 🔎 Multi-Agent AI Research Assistant

An AI-powered research assistant that generates structured research reports using multiple AI agents, web search, and workflow orchestration.

## 🚀 Project Overview

This project automates the research process using CrewAI and LangGraph.

Users can enter a research topic, select the target audience, and choose the report depth. The system searches the web, analyzes information, checks evidence, and generates a structured Markdown research report with source URLs.

## ✨ Features

- Multi-agent research workflow using CrewAI
- Workflow orchestration using LangGraph
- LLM integration using Groq
- Web search using Tavily API
- Automated research planning and analysis
- Fact-checking for unsupported claims and uncertainties
- Quality checks for report structure and source URLs
- Interactive Streamlit user interface
- Downloadable Markdown research reports

## 🛠️ Technologies Used

- Python
- Streamlit
- CrewAI
- LangGraph
- Groq
- Tavily Search API
- Requests
- python-dotenv

## 🏗️ Project Structure

```text
AI-Research-Assistant/
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── tools.py
│   ├── agents.py
│   ├── tasks.py
│   ├── crew.py
│   ├── graph.py
│   └── state.py
│
└── reports/
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Research-Assistant.git
```

### 2. Navigate to the project folder

```bash
cd AI-Research-Assistant
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API keys

Create a `.env` file in the project root using `.env.example` as a reference.

Add your API keys:

```env
LLM_MODEL=groq/openai/gpt-oss-120b

GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key

MAX_RESEARCH_RESULTS=2
MAX_RETRIES=0
```

Get API keys from:

- Groq: https://console.groq.com/
- Tavily: https://app.tavily.com/

**Important:** Never upload your `.env` file or expose API keys publicly.

### 7. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔄 Workflow Architecture

1. **User Input:** Enter a research topic, audience, and report depth.
2. **Planning:** LangGraph creates focused research questions.
3. **Web Research:** Tavily retrieves relevant web search results.
4. **Research:** CrewAI agents organize and summarize the supplied evidence.
5. **Analysis:** Identify key findings, benefits, risks, and limitations.
6. **Fact Checking:** Review unsupported claims and uncertainties.
7. **Report Writing:** Generate a structured Markdown report.
8. **Quality Check:** Check for a Sources section and source URLs.
9. **Output:** Display and download the final report.

## 🤖 AI Agents

| Agent | Responsibility |
|---|---|
| Research Planner | Creates research questions |
| Research Analyst | Organizes web search evidence |
| Analyst | Identifies findings and limitations |
| Fact Checker | Reviews unsupported claims |
| Report Writer | Generates the final report |

## 📄 Output

The application generates a Markdown research report containing:

- Executive Summary
- Key Findings
- Analysis
- Risks and Limitations
- Conclusion
- Sources

## ⚠️ Limitations

- Search results depend on Tavily availability and search quality.
- The quality check verifies the presence of a Sources section and URLs, not whether URLs are reachable or citations are factually correct.
- Research findings should be independently reviewed before important decisions.
- Automatic retries are disabled by default.

## 👨‍💻 Author

**GOWTHAM 

                                            ## 🎥 Working Demo

https://github.com/user-attachments/assets/4245b664-1a19-4f0a-9ddd-7077e399103e

**

GitHub: https://github.com/gautamtoni

---

⭐ If you find this project useful, consider giving it a star!
