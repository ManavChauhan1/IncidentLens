from docx import Document
from pathlib import Path

def extract_docx_content(docx_path):

    docx_path = Path(docx_path)

    if not docx_path.exists():
        raise FileNotFoundError(f"DOCX file not found: {docx_path}")

    if docx_path.suffix.lower() != ".docx":
        raise ValueError("Invalid file format. Expected a .docx file")

    document = Document(docx_path)

    paragraphs = []

    for paragraph in document.paragraphs:
        text = paragraph.text.strip()

        if text:
            paragraphs.append({
                "text": text,
                "style": paragraph.style.name
            })

    tables = []

    for table_number, table in enumerate(
        document.tables, start=1
    ):

        table_rows = []

        for row in table.rows:

            row_data = []

            for cell in row.cells:
                row_data.append(cell.text.strip())

            table_rows.append(row_data)
        
        tables.append({
            "table_number": table_number,
            "rows": table_rows
        })

    full_text_parts = []

    for paragraph in paragraphs:
        full_text_parts.append(paragraph["text"])

    for table in tables:
        for row in table["rows"]:
            full_text_parts.append(" | ".join(row))

    full_text = "\n".join(full_text_parts)

    return {
        "document_name": docx_path.name,
        "paragraph_count": len(paragraphs),
        "table_count": len(tables),
        "paragraphs": paragraphs,
        "tables": tables,
        "full_text": full_text
    }