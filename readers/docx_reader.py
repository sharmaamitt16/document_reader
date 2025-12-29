from docx import Document
from pathlib import Path
from logging_config.logger import logger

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
    logger.info("Reading DOCX file: %s", file_path)

    path = Path(file_path)
    if not path.exists():
        logger.error("DOCX file not found: %s", file_path)
        raise FileNotFoundError(f"DOCX not found: {file_path}")

    try:
        document = Document(path)
        paragraphs = [p.text for p in document.paragraphs if p.text.strip()]
    except Exception as e:
        logger.error("Error reading DOCX %s: %s", file_path, str(e))
        raise ValueError(f"Error reading DOCX {file_path}: {str(e)}")

    if not paragraphs:
        raise ValueError(f"No text could be extracted from DOCX: {file_path}")

    logger.info("Extracted %d paragraphs from DOCX: %s", len(paragraphs), file_path)
    return "\n".join(paragraphs)
