import pdfplumber
from pathlib import Path
from logging_config.logger import logger


def read_pdf(file_path: str) -> str:
    """
    Extract text from a PDF file.

    Args:
        file_path: Path to the PDF file

    Returns:
        Extracted text content

    Raises:
        FileNotFoundError: If the PDF file doesn't exist
        ValueError: If the PDF is corrupted or empty
    """
    logger.info("Reading PDF file: %s", file_path)

    path = Path(file_path)
    if not path.exists():
        logger.error("PDF file not found: %s", file_path)
        raise FileNotFoundError(f"PDF not found: {file_path}")

    pages = []

    try:
        with pdfplumber.open(path) as pdf:
            logger.info("PDF opened successfully: %s", file_path)
            if len(pdf.pages) == 0:
                raise ValueError(f"PDF file is empty: {file_path}")

            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    pages.append(text)
    except Exception as e:
        logger.error("Error reading PDF %s: %s", file_path, str(e))
        raise ValueError(f"Error reading PDF {file_path}: {str(e)}")

    if not pages:
        raise ValueError(f"No text could be extracted from PDF: {file_path}")

    logger.info("Successfully extracted text from PDF: %s", file_path)
    return "\n".join(pages)
