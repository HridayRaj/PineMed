"""Gemini (Google) client wrapper using LangChain.

Provides get_llm() returning a configured Gemini Flash model.
"""
from typing import Any

try:
    from langchain_google_genai import ChatGoogleGenerativeAI
except Exception:  # pragma: no cover - import may fail in tests
    ChatGoogleGenerativeAI = None  # type: ignore


def get_llm() -> Any:
    """Return a configured Gemini (gemini-1.5-flash) model via LangChain.

    Returns a LangChain LLM instance. Raises RuntimeError if the required
    library is not installed.
    """
    if ChatGoogleGenerativeAI is None:
        raise RuntimeError("langchain_google_genai is not available. Install langchain_google_genai to use Gemini client.")

    return ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0, max_output_tokens=1024)
