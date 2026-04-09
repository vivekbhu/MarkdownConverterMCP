from io import BytesIO

from markitdown import MarkItDown, StreamInfo
from pydantic import Field


def binary_document_to_markdown(
    binary_data: bytes = Field(description="Raw binary content of the PDF or DOCX file"),
    file_type: str = Field(
        description="File extension indicating the document type, e.g. 'pdf' or 'docx'"
    ),
) -> str:
    """Convert binary PDF or DOCX document data to markdown-formatted text.

    Accepts the raw bytes of a document and a file type hint, converts the
    document content using markitdown, and returns the result as a markdown string.

    When to use:
    - When you need to extract readable text from a PDF or DOCX file
    - When you need to convert document content for downstream processing or display

    When not to use:
    - For scanned/image-only PDFs (no text layer — output will be empty)
    - For file formats other than PDF and DOCX

    Examples:
    >>> with open("report.pdf", "rb") as f:
    ...     md = binary_document_to_markdown(f.read(), "pdf")
    >>> with open("brief.docx", "rb") as f:
    ...     md = binary_document_to_markdown(f.read(), "docx")
    """
    if binary_data is None:
        raise TypeError("binary_data must be bytes, got None")

    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content
