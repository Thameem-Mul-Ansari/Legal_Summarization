"""Framework-independent core for VidhAI.

Nothing in this package imports Streamlit, so the same logic can be reused by the
FastAPI backend (PR 2) and covered by plain pytest tests.
"""
from .config import Settings, get_settings
from .pdf_export import summary_to_pdf
from .pdf_reader import (
    InvalidPDFError,
    extract_pages,
    format_for_prompt,
    has_text,
    render_pages,
)
from .summarizer import (
    DocumentTooLongError,
    EmptyDocumentError,
    SummaryError,
    get_legal_summary,
)
from .summary_types import SummaryType

__all__ = [
    "Settings",
    "get_settings",
    "summary_to_pdf",
    "InvalidPDFError",
    "extract_pages",
    "format_for_prompt",
    "has_text",
    "render_pages",
    "DocumentTooLongError",
    "EmptyDocumentError",
    "SummaryError",
    "get_legal_summary",
    "SummaryType",
]
