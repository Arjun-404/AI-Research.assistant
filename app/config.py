import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")


def _get_env(name: str, default: str | None = None) -> str:
    """Return an environment variable, or fall back to default / raise if missing."""
    value = os.getenv(name, "").strip()
    if value:
        return value
    if default is not None:
        return default
    raise ValueError(f"Missing required environment variable: {name}")


def get_model_provider() -> str:
    """Return the configured model provider name."""
    return os.getenv("MODEL_PROVIDER", "gemini").strip().lower()


def get_gemini_api_key() -> str:
    """Return the Gemini API key."""
    return _get_env("GEMINI_API_KEY")


def get_gemini_model() -> str:
    """Return the Gemini model name."""
    return _get_env("GEMINI_MODEL", "gemini-3.5-flash-lite")


def get_gemini_base_url() -> str:
    """Return the Gemini OpenAI-compatible base URL."""
    return _get_env("GEMINI_BASE_URL")
