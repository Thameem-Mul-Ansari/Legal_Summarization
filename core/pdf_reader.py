"""PDF text extraction and page previews (PyMuPDF)."""
from __future__ import annotations

import pymupdf


class InvalidPDFError(ValueError):
    """The uploaded bytes are not a readable PDF."""


def _open(pdf_bytes: bytes) -> pymupdf.Document:
    if not pdf_bytes:
        raise InvalidPDFError("The uploaded file is empty.")
    try:
        return pymupdf.open(stream=pdf_bytes, filetype="pdf")
    except (pymupdf.FileDataError, RuntimeError) as exc:
        raise InvalidPDFError("The uploaded file is not a valid PDF.") from exc


def extract_pages(pdf_bytes: bytes) -> list[str]:
    """Return the text of each page, in order (an empty string for image-only pages)."""
    with _open(pdf_bytes) as doc:
        return [page.get_text("text").strip() for page in doc]


def render_pages(pdf_bytes: bytes, max_pages: int | None = None, zoom: float = 1.5) -> list[bytes]:
    """Return PNG bytes for the first `max_pages` pages (all pages if None)."""
    matrix = pymupdf.Matrix(zoom, zoom)
    with _open(pdf_bytes) as doc:
        count = len(doc) if max_pages is None else min(max_pages, len(doc))
        return [doc[i].get_pixmap(matrix=matrix).tobytes("png") for i in range(count)]


def has_text(pages: list[str]) -> bool:
    return any(page.strip() for page in pages)


def format_for_prompt(pages: list[str]) -> str:
    """Join pages into one string with [Page N] markers so the model can cite pages."""
    return "\n\n".join(f"[Page {number}]\n{text}" for number, text in enumerate(pages, 1) if text.strip())
