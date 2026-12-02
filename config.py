

import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
NEWSAPI_KEY = os.getenv("NEWSAPI_KEY")

# Any OpenAI-compatible server works. For a local model with Ollama:
#   OPENAI_BASE_URL=http://localhost:11434/v1  LLM_MODEL=qwen2.5:3b  (OPENAI_API_KEY can be any text)
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")

DEFAULT_NEWS_LANGUAGE = "en"
DEFAULT_NEWS_COUNTRY = "us"
