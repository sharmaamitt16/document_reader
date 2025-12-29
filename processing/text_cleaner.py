import re
from logging_config.logger import logger

def process_text(raw_text: str) -> str:
    """
    Basic, deterministic text cleanup.
    """

    if not raw_text:
        logger.warning("Received empty text for processing.")
        return ""

    logger.info("Starting text cleanup processing.")
    text = raw_text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"[ \t]{2,}", " ", text)

    logger.info("Text cleanup processing completed.")
    return text.strip()
