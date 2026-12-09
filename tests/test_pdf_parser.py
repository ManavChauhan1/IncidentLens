from pathlib import Path
from app.ingestion.pdf_parser import extract_pdf_text

BASE_DIR = Path(__file__).resolve().parent.parent

PDF_PATH = BASE_DIR/"sample.pdf"

def test_valid_pdf():
    """Test PDF text extraction"""

    result = extract_pdf_text(PDF_PATH)

    print("\nDocument: ", result["document_name"])
    print("Total Pages: ", result["page_count"])

    for page in result["pages"]:
        print(f"\nPage {page['page_number']}:")
        print(page["text"])

    assert result["document_name"] == "sample.pdf"
    assert result["page_count"] > 0
    assert len(result["pages"]) == result["page_count"]

def test_invalid_pdf():
    """Test Handling non existing PDF"""

    invalid_path = BASE_DIR/"nonexistent.pdf"

    try:
        extract_pdf_text(invalid_path)
    except FileNotFoundError:
        print("\nInvalid PDF test passed:")
    else:
        raise AssertionError("Expected FileNotFoundError")

if __name__ == "__main__":
    test_valid_pdf()
    test_invalid_pdf()

    print("\nAll tests completed!")