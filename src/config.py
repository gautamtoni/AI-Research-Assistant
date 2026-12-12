
import os
from dotenv import load_dotenv

load_dotenv()

LLM_MODEL = os.getenv(
    "LLM_MODEL",
    "groq/openai/gpt-oss-120b"
)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

MAX_RESEARCH_RESULTS = int(
    os.getenv("MAX_RESEARCH_RESULTS", "2")
)

MAX_RETRIES = int(
    os.getenv("MAX_RETRIES", "0")
)


def validate_config():

    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is missing in .env")

    if not TAVILY_API_KEY:
        raise ValueError("TAVILY_API_KEY is missing in .env")

    return True
