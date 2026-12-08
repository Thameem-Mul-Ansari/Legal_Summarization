"""Settings loaded once from environment variables (and an optional .env file)."""
from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache

from dotenv import load_dotenv


def _optional(name: str) -> str | None:
    value = os.getenv(name, "").strip()
    return value or None


@dataclass(frozen=True)
class Settings:
    groq_api_key: str | None
    # Groq retires models regularly; change the model in .env, not in code.
    groq_model: str = "openai/gpt-oss-120b"
    temperature: float = 0.2
    max_output_tokens: int = 4096
    # ~4 characters per token, so 300k characters is roughly 75k tokens, which
    # fits a 131k-token context. Longer documents need chunking (planned for PR 4).
    max_input_chars: int = 300_000
    # Only sent when set, e.g. "low" / "medium" / "high" for gpt-oss models.
    reasoning_effort: str | None = None
    request_timeout: float = 120.0
    preview_pages: int = 30


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    load_dotenv()
    defaults = Settings(groq_api_key=None)
    return Settings(
        groq_api_key=_optional("GROQ_API_KEY"),
        groq_model=_optional("GROQ_MODEL") or defaults.groq_model,
        temperature=float(os.getenv("GROQ_TEMPERATURE", defaults.temperature)),
        max_output_tokens=int(os.getenv("GROQ_MAX_OUTPUT_TOKENS", defaults.max_output_tokens)),
        max_input_chars=int(os.getenv("MAX_INPUT_CHARS", defaults.max_input_chars)),
        reasoning_effort=_optional("GROQ_REASONING_EFFORT"),
        request_timeout=float(os.getenv("GROQ_TIMEOUT", defaults.request_timeout)),
        preview_pages=int(os.getenv("PREVIEW_PAGES", defaults.preview_pages)),
    )
