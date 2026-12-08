import hashlib
import os

import streamlit as st

from core import (
    InvalidPDFError,
    SummaryError,
    SummaryType,
    extract_pages,
    get_legal_summary,
    get_settings,
    has_text,
    render_pages,
    summary_to_pdf,
)
from styles import STYLE_CSS

st.set_page_config(
    page_title="VIDH-AI: Legal Summarization Tool",
    page_icon="assets/lingo.jpeg",
    layout="wide",
)
st.markdown(f"<style>{STYLE_CSS}</style>", unsafe_allow_html=True)

settings = get_settings()
if not settings.groq_api_key:
    st.error("GROQ API Key is not set. Please check your .env file.")
    st.stop()


# Streamlit reruns the whole script on every click, so cache the expensive PDF work.
@st.cache_data(show_spinner=False, max_entries=5)
def cached_pages(pdf_bytes: bytes) -> list[str]:
    return extract_pages(pdf_bytes)


@st.cache_data(show_spinner=False, max_entries=5)
def cached_previews(pdf_bytes: bytes, max_pages: int) -> list[bytes]:
    return render_pages(pdf_bytes, max_pages=max_pages)


with st.sidebar:
    st.image("assets/background.gif", width='stretch')
    uploaded_file = st.file_uploader("Upload your legal document (PDF)", type="pdf")

    st.subheader("Select Summary Type")
    clicked: SummaryType | None = None
    st.markdown('<div class="sidebar-grid">', unsafe_allow_html=True)
    for summary_type in SummaryType:
        if st.button(summary_type.label, key=f"btn_{summary_type.value}"):
            clicked = summary_type
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<h1 class='centered'>VIDH-AI: Legal Summarization Tool</h1>", unsafe_allow_html=True)

if not uploaded_file:
    st.info("Please upload a PDF document to start.")
    st.stop()

pdf_bytes = uploaded_file.getvalue()

# Clear the previous summary when a different file is uploaded.
file_id = hashlib.sha256(pdf_bytes).hexdigest()
if st.session_state.get("file_id") != file_id:
    st.session_state.update(file_id=file_id, summary=None, summary_type=None, summary_pdf=None)

try:
    pages = cached_pages(pdf_bytes)
except InvalidPDFError as exc:
    st.error(str(exc))
    st.stop()

col1, spacer, col2 = st.columns([1, 0.2, 2])

with col1:
    st.markdown("<h3 class='centered'>Uploaded PDF</h3>", unsafe_allow_html=True)
    for number, image in enumerate(cached_previews(pdf_bytes, settings.preview_pages), 1):
        st.image(image, caption=f"Page {number}", width='stretch')
    if len(pages) > settings.preview_pages:
        st.caption(f"Showing the first {settings.preview_pages} of {len(pages)} pages.")

with col2:
    st.markdown("<h3 class='centered'>Legal Summary</h3>", unsafe_allow_html=True)

    if not has_text(pages):
        st.warning("No text was found in this PDF. It may be a scanned document, which needs OCR (not supported yet).")
    elif clicked:
        with st.spinner(f"Generating {clicked.label}..."):
            try:
                summary = get_legal_summary(pages, clicked)
            except SummaryError as exc:
                st.error(str(exc))
            else:
                st.session_state.update(summary=summary, summary_type=clicked, summary_pdf=None)

    if st.session_state.get("summary"):
        summary_type: SummaryType = st.session_state.summary_type
        st.markdown(st.session_state.summary)

        # Build the PDF once per summary, not on every rerun.
        if st.session_state.summary_pdf is None:
            st.session_state.summary_pdf = summary_to_pdf(st.session_state.summary, title=summary_type.label)

        original_name = os.path.splitext(uploaded_file.name)[0]
        st.download_button(
            label="Download PDF",
            data=st.session_state.summary_pdf,
            file_name=f"{original_name}_{summary_type.value}_summary.pdf",
            mime="application/pdf",
        )
