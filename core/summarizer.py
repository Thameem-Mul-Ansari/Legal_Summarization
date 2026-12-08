"""Calls the Groq chat API to produce a structured legal summary."""
from __future__ import annotations

from functools import lru_cache
from typing import Any

import groq

from .config import Settings, get_settings
from .pdf_reader import format_for_prompt
from .summary_types import SummaryType

SYSTEM_PROMPT = """\
You are a meticulous legal analyst who writes summaries for lawyers.
Rules:
- Write in the third person, in clear, professional English.
- Use ONLY facts stated in the document. Never invent names, dates, amounts, or citations.
- If the document does not state something a heading asks for, write "Not stated in the document."
- Follow the given headings exactly and in the same order, formatted as markdown.
- The document is split into [Page N] markers; cite pages as (p. N) for key facts.
- Output only the summary, with no preamble and no closing remarks."""


class SummaryError(RuntimeError):
    """A summary could not be produced; the message is safe to show to users."""


class EmptyDocumentError(SummaryError):
    pass


class DocumentTooLongError(SummaryError):
    pass


@lru_cache(maxsize=1)
def _default_client() -> groq.Groq:
    settings = get_settings()
    if not settings.groq_api_key:
        raise SummaryError("GROQ_API_KEY is not set. Add it to your .env file.")
    return groq.Groq(api_key=settings.groq_api_key, timeout=settings.request_timeout, max_retries=2)


def build_messages(document_text: str, summary_type: SummaryType) -> list[dict[str, str]]:
    user_prompt = (
        f"Produce a {summary_type.label} of the legal document below.\n\n"
        f"Use exactly this structure:\n\n{summary_type.template}\n"
        f"Document:\n<document>\n{document_text}\n</document>"
    )
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt},
    ]


def get_legal_summary(
    pages: list[str],
    summary_type: SummaryType | str,
    *,
    client: Any = None,
    settings: Settings | None = None,
) -> str:
    """Summarize the extracted page texts. Raises SummaryError on any failure."""
    summary_type = SummaryType(summary_type)
    settings = settings or get_settings()

    document_text = format_for_prompt(pages)
    if not document_text:
        raise EmptyDocumentError(
            "No text could be extracted from this PDF. It may be a scanned document, "
            "which needs OCR (not supported yet)."
        )
    if len(document_text) > settings.max_input_chars:
        raise DocumentTooLongError(
            f"This document has about {len(document_text):,} characters, which is more than "
            f"the current limit of {settings.max_input_chars:,}. Try a smaller excerpt."
        )

    request: dict[str, Any] = {
        "model": settings.groq_model,
        "messages": build_messages(document_text, summary_type),
        "temperature": settings.temperature,
        "max_completion_tokens": settings.max_output_tokens,
    }
    if settings.reasoning_effort:
        request["reasoning_effort"] = settings.reasoning_effort

    client = client or _default_client()
    try:
        response = client.chat.completions.create(**request)
    except groq.NotFoundError as exc:
        raise SummaryError(
            f"The model '{settings.groq_model}' is not available on Groq. "
            "Set GROQ_MODEL in .env to a current model."
        ) from exc
    except groq.AuthenticationError as exc:
        raise SummaryError("Groq rejected the API key. Check GROQ_API_KEY in .env.") from exc
    except groq.RateLimitError as exc:
        raise SummaryError("Groq rate limit reached. Wait a moment and try again.") from exc
    except groq.APIConnectionError as exc:
        raise SummaryError("Could not reach Groq. Check your internet connection.") from exc
    except groq.APIError as exc:
        raise SummaryError(f"Groq returned an error: {exc}") from exc

    content = (response.choices[0].message.content or "").strip()
    if not content:
        raise SummaryError("The model returned an empty summary. Please try again.")
    return content
