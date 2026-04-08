# app/services/parser.py
import fitz  # PyMuPDF
from docx import Document


def parse_pdf(path: str) -> list[dict]:
    """Return list of {page_number, text} dicts from a PDF file."""
    doc = fitz.open(path)
    pages = []
    for i, page in enumerate(doc, start=1):
        text = page.get_text().strip()
        if text:
            pages.append({"page_number": i, "text": text})
    doc.close()
    return pages


def parse_docx(path: str) -> list[dict]:
    """Return list of {page_number, text} dicts from a DOCX file.
    
    DOCX has no native page numbering, so every paragraph group is treated
    as page 1.
    """
    doc = Document(path)
    full_text = "\n".join(p.text for p in doc.paragraphs if p.text.strip())
    return [{"page_number": 1, "text": full_text}]
