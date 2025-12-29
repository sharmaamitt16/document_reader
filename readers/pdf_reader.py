import pdfplumber
from pathlib import Path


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
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {file_path}")

    pages = []

    try:
        with pdfplumber.open(path) as pdf:
            if len(pdf.pages) == 0:
                raise ValueError(f"PDF file is empty: {file_path}")

            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    pages.append(text)
    except Exception as e:
        raise ValueError(f"Error reading PDF {file_path}: {str(e)}")

    if not pages:
        raise ValueError(f"No text could be extracted from PDF: {file_path}")

    return "\n".join(pages)
