from readers.pdf_reader import read_pdf
from readers.docx_reader import read_docx
from processing.text_cleaner import process_text
from chunking.text_splitter import chunk_text
from config.settings import BASE_DIR, MAX_PREVIEW_CHARS, CHUNK_SIZE, CHUNK_OVERLAP
import argparse
from pathlib import Path
from logging_config.logger import logger


def process_document(file_path: str, show_chunks: bool = False):
    """Process a single document and optionally display chunks."""
    logger.info("Document processing started for: %s", file_path)
    path = Path(file_path)

    try:
        # Read based on file extension
        if path.suffix.lower() == '.pdf':
            raw_text = read_pdf(file_path)
            doc_type = "PDF"
        elif path.suffix.lower() == '.docx':
            raw_text = read_docx(file_path)
            doc_type = "DOCX"
        else:
            print(f"Unsupported file format: {path.suffix}")
            return

        # Process text
        cleaned_text = process_text(raw_text)

        # Output results
        print(f"\n====== {doc_type} OUTPUT: {path.name} ======")
        print(f"Original length: {len(raw_text)} characters")
        print(f"Cleaned length: {len(cleaned_text)} characters")
        print(f"\nPreview:\n{cleaned_text[:MAX_PREVIEW_CHARS]}...")

        # Chunk text if requested
        if show_chunks:
            chunks = chunk_text(cleaned_text, CHUNK_SIZE, CHUNK_OVERLAP)
            print(f"\n====== CHUNKS ======")
            print(f"Total chunks: {len(chunks)}")
            print(f"\nFirst chunk preview:\n{chunks[0][:200]}..." if chunks else "No chunks created")

    except FileNotFoundError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected error processing {file_path}: {e}")

    logger.info("Document processing completed for: %s", file_path)

def main():
    parser = argparse.ArgumentParser(description='Process documents (PDF/DOCX)')
    parser.add_argument('--file', type=str, help='Path to a specific file')
    parser.add_argument('--chunks', action='store_true', help='Display chunk information')
    args = parser.parse_args()

    if args.file:
        process_document(args.file, args.chunks)
    else:
        # Default behavior - process sample files
        pdf_path = BASE_DIR / "sample.pdf"
        docx_path = BASE_DIR / "sample.docx"

        if pdf_path.exists():
            process_document(str(pdf_path), args.chunks)

        if docx_path.exists():
            process_document(str(docx_path), args.chunks)


if __name__ == "__main__":
    main()
