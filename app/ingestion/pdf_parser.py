import pymupdf
import os
from pathlib import Path

def extract_pdf_text(pdf_path):
    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError(f"Only PDF files are supprted.")

    pages_text = []

    with pymupdf.open(pdf_path) as document:
        total_pages = document.page_count

        for page_number, page in enumerate(document, start=1):
            text = page.get_text()

            pages_text.append({
                "page_number": page_number,
                "text": text.strip()
            })

    return {
        "document_name": pdf_path.name,
        "page_count": total_pages,
        "pages": pages_text
    }