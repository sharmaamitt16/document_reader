from langchain_text_splitters import RecursiveCharacterTextSplitter
from typing import List
from logging_config.logger import logger


def chunk_text(text: str, chunk_size: int = 1000, chunk_overlap: int = 200) -> List[str]:
    """
    Split text into chunks with configurable size and overlap.

    Args:
        text: The text to split
        chunk_size: Maximum characters per chunk
        chunk_overlap: Number of overlapping characters between chunks

    Returns:
        List of text chunks
    """
    logger.info("Starting text chunking with chunk_size=%d and chunk_overlap=%d", chunk_size, chunk_overlap)

    if not text:
        return []

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = splitter.split_text(text)

    logger.info("Completed text chunking into %d chunks", len(chunks))

    return chunks

