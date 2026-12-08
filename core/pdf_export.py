"""Render a markdown summary to PDF with a Unicode font (fpdf2)."""
from __future__ import annotations

import re
from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

FONT_DIR = Path(__file__).resolve().parent.parent / "assets" / "fonts"
FONT = "DejaVu"
BODY_SIZE = 11

_HEADING = re.compile(r"^\s*#{1,6}\s+(.*?)\s*#*\s*$")
_BULLET = re.compile(r"^(\s*)[-*+]\s+")
_TABLE_DIVIDER = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")
_HR = re.compile(r"^\s*([-*_])(\s*\1){2,}\s*$")


def _sanitize(line: str) -> str:
    """Neutralise markers that fpdf2's mini-markdown would misread.

    fpdf2 treats ``--`` as underline and ``__`` as italic, so only ``**`` bold is kept.
    """
    line = re.sub(r"<br\s*/?>", " ", line, flags=re.IGNORECASE)
    line = re.sub(r"-{2,}", "—", line)
    line = re.sub(r"_{2,}", "_", line)
    return line.replace("~~", "")


def _new_pdf() -> FPDF:
    pdf = FPDF(format="A4")
    pdf.set_margins(18, 18, 18)
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.add_font(FONT, "", str(FONT_DIR / "DejaVuSans.ttf"))
    pdf.add_font(FONT, "B", str(FONT_DIR / "DejaVuSans-Bold.ttf"))
    return pdf


def summary_to_pdf(summary: str, title: str | None = None) -> bytes:
    pdf = _new_pdf()
    pdf.add_page()
    line_break = {"new_x": XPos.LMARGIN, "new_y": YPos.NEXT}

    if title:
        pdf.set_font(FONT, "B", 15)
        pdf.multi_cell(0, 8, _sanitize(title), **line_break)
        pdf.ln(4)

    for raw in summary.splitlines():
        if _TABLE_DIVIDER.match(raw) or _HR.match(raw):
            continue
        line = _sanitize(raw).rstrip()
        if not line.strip():
            pdf.ln(2)
            continue

        heading = _HEADING.match(line)
        if heading:
            pdf.ln(2)
            pdf.set_font(FONT, "B", 12.5)
            pdf.multi_cell(0, 7, heading.group(1).replace("**", ""), **line_break)
            pdf.ln(1)
            continue

        indent = 0.0
        bullet = _BULLET.match(line)
        if bullet:
            indent = 4 + 4 * (len(bullet.group(1).expandtabs(4)) // 2)
            line = "• " + line[bullet.end():]

        pdf.set_font(FONT, "", BODY_SIZE)
        pdf.set_x(pdf.l_margin + indent)
        pdf.multi_cell(0, 6, line.strip(), markdown=True, **line_break)

    return bytes(pdf.output())
