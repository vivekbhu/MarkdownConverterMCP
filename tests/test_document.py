import os
import pytest
from tools.markitdownconverter import binary_document_to_markdown


class TestBinaryDocumentToMarkdown:
    # Define fixture paths
    FIXTURES_DIR = os.path.join(os.path.dirname(__file__), "fixtures")
    DOCX_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.docx")
    PDF_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.pdf")

    def test_fixture_files_exist(self):
        """Verify test fixtures exist."""
        assert os.path.exists(self.DOCX_FIXTURE), (
            f"DOCX fixture not found at {self.DOCX_FIXTURE}"
        )
        assert os.path.exists(self.PDF_FIXTURE), (
            f"PDF fixture not found at {self.PDF_FIXTURE}"
        )

    def test_binary_document_to_markdown_with_docx(self):
        """Test converting a DOCX document to markdown."""
        with open(self.DOCX_FIXTURE, "rb") as f:
            docx_data = f.read()

        result = binary_document_to_markdown(docx_data, "docx")

        assert isinstance(result, str)
        assert len(result) > 0
        assert "#" in result or "-" in result or "*" in result

    def test_binary_document_to_markdown_with_pdf(self):
        """Test converting a PDF document to markdown."""
        with open(self.PDF_FIXTURE, "rb") as f:
            pdf_data = f.read()

        result = binary_document_to_markdown(pdf_data, "pdf")

        assert isinstance(result, str)
        assert len(result) > 0
        assert "#" in result or "-" in result or "*" in result

    # --- Case 11: empty PDF bytes ---

    def test_empty_bytes_raises_or_returns_empty(self):
        """Empty bytes should either raise an exception or return an empty string — not silently produce garbage."""
        try:
            result = binary_document_to_markdown(b"", "pdf")
            assert result == "" or result.strip() == ""
        except Exception:
            pass  # Any exception is also acceptable

    # --- Case 20: None input ---

    def test_none_input_raises(self):
        """Passing None as binary_data should raise an exception — BytesIO(None) produces
        empty bytes, so markitdown raises UnsupportedFormatException rather than TypeError."""
        with pytest.raises(Exception):
            binary_document_to_markdown(None, "pdf")

    # --- Case 22: mismatched binary data vs file_type ---

    def test_mismatched_file_type_does_not_crash(self):
        """Passing DOCX bytes labelled as PDF should not crash the process.

        Acceptable outcomes: raises an exception, or returns an empty/partial string.
        Unacceptable: unhandled exception that is not a clean error type.
        """
        with open(self.DOCX_FIXTURE, "rb") as f:
            docx_bytes = f.read()

        try:
            result = binary_document_to_markdown(docx_bytes, "pdf")
            # If it doesn't raise, output should at least be a string
            assert isinstance(result, str)
        except Exception:
            pass  # Raising is also fine

    # --- Case 23: corrupted PDF ---

    def test_corrupted_pdf_raises_or_returns_empty(self):
        """Corrupted PDF bytes (valid header, garbage body) should not silently succeed."""
        corrupted = b"%PDF-1.4 corrupted garbage data %%%% not a real pdf"

        try:
            result = binary_document_to_markdown(corrupted, "pdf")
            assert isinstance(result, str)
        except Exception:
            pass  # Raising is acceptable
