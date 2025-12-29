from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent.parent / "data" / "input"

# Chunking configuration
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Output configuration
OUTPUT_DIR = Path(__file__).parent.parent / "data" / "output"
MAX_PREVIEW_CHARS = 500

# Supported file formats
SUPPORTED_FORMATS = ['.pdf', '.docx']
