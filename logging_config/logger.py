import logging
import sys

# Configure logging once, centrally
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)

# Application-level logger
logger = logging.getLogger("document_reader")
