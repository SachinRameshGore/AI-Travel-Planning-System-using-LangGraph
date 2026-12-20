from functools import lru_cache
from langchain_groq import ChatGroq
from backend.config import settings

@lru_cache(maxsize=1)
def get_llm() -> ChatGroq:
    if not settings.groq_api_key:
        raise RuntimeError("GROQ_API_KEY is not configured.")
    return ChatGroq(
        model=settings.groq_model,
        api_key=settings.groq_api_key,
        temperature=0.2,
        timeout=60,
        max_retries=2,
    )
