from docx import Document
from pathlib import Path


def read_docx(file_path: str) -> str:
    """
    Extract text from a DOCX file.

    Args:
        file_path: Path to the DOCX file

    Returns:
        Extracted text content

    Raises:
        FileNotFoundError: If the DOCX file doesn't exist
        ValueError: If the DOCX is corrupted or empty
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"DOCX not found: {file_path}")

    try:
        document = Document(path)
        paragraphs = [p.text for p in document.paragraphs if p.text.strip()]
    except Exception as e:
        raise ValueError(f"Error reading DOCX {file_path}: {str(e)}")

    if not paragraphs:
        raise ValueError(f"No text could be extracted from DOCX: {file_path}")

    return "\n".join(paragraphs)
