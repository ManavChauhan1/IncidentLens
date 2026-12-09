from pathlib import Path
from app.ingestion.docx_parser import extract_docx_content

BASE_DIR = Path(__file__).resolve().parent.parent

DOCX_PATH = (
    BASE_DIR
    / "sample_sops"
    / "incidentlens_sample_sop.docx"
)

def test_valid_docx():

    result = extract_docx_content(DOCX_PATH)

    print("\nDocument:", result["document_name"])
    print("Paragraphs:", result["paragraph_count"])
    print("Tables:", result["table_count"])

    print("\nExtracted Paragraphs:")

    for paragraph in result["paragraphs"]:
        print(f"\nStyle: {paragraph['style']}")
        print(f"Text: {paragraph['text']}")

    print("\nExtracted Tables:")

    for table in result["tables"]:
        print("\nTable Number: {table['table_number']}")

        for row in table["rows"]:
            print(row)

    print("\nFull Text:")
    print(result["full_text"])

    assert result["document_name"] == DOCX_PATH.name
    assert result["paragraph_count"] > 0
    assert result["table_count"] > 0

    assert len(result["paragraphs"]) == result["paragraph_count"]
    assert len(result["tables"]) == result["table_count"]

    assert any(
        "company network" in p["text"]
        for p in result["paragraphs"]
    )

    assert "Network unavailable" in result["full_text"]

    print("\nValid DOCX test passed!")


def test_invalid_docx():
    invalid_path = BASE_DIR / "nonexistent.docx"

    try:
        extract_docx_content(invalid_path)
    except FileNotFoundError:
        print("\nInvalid DOCX test passed!")
    else:
        raise AssertionError(
            "Expected FileNotFoundError"
        )

if __name__ == "__main__":

    test_valid_docx()
    test_invalid_docx()

    print("\nAll DOCX tests completed!")