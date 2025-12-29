# Document Reader and Chunking System

## About

The Document Reader and Chunking System is a production-ready Python solution that:

- 📄 **Extracts text** from PDF files using `pdfplumber` with robust error handling
- 📝 **Extracts text** from DOCX files using `python-docx` with paragraph preservation
- 🧹 **Preprocesses text** to clean and normalize extracted content
- ✂️ **Chunks text intelligently** using `langchain-text-splitters` with configurable overlap
- 🔧 **Provides CLI interface** for easy document processing
- 🎯 **Offers flexible API** for integration into larger systems
- 📊 **Comprehensive logging** for debugging and monitoring

## Key Features

- ✅ **Multi-format support**: PDF and DOCX files
- ✅ **Smart text chunking**: Maintains context with configurable overlap
- ✅ **Robust error handling**: Comprehensive validation and informative error messages
- ✅ **Clean architecture**: Modular design with separation of concerns
- ✅ **Command-line interface**: Process documents without writing code
- ✅ **Python API**: Programmatic access for integration
- ✅ **Type hints**: Full type annotations for better IDE support
- ✅ **Configurable**: Customize chunk sizes, paths, and behavior
- ✅ **Centralized logging**: Detailed logging throughout the processing pipeline

## Project Structure

```
document_reader/
├── chunking/                   # Text chunking modules
│   ├── __init__.py
│   └── text_splitter.py        # Text splitting logic with logging
├── config/                     # Configuration module
│   ├── __init__.py
│   └── settings.py             # Project settings and constants
├── data/                       # Data directory
│   ├── input/                  # Place your documents here
│   │   ├── sample.pdf                 
│   │   ├── sample.docx                
│   └── output/                 # Processed output location
├── logging_config/             # Logging configuration
│   ├── __init__.py
│   └── logger.py               # Centralized logger setup
├── processing/                 # Text processing modules
│   ├── __init__.py
│   └── text_cleaner.py         # Text cleaning utilities with logging
├── readers/                    # Document reading modules
│   ├── __init__.py
│   ├── docx_reader.py          # DOCX extraction logic with logging
│   └── pdf_reader.py           # PDF extraction logic with logging
├── .gitignore                  # Git ignore rules
├── main.py                     # CLI entry point with logging
├── README.md                   # This file
└── requirements.txt            # Python dependencies
```

## For Developers

### Architecture Overview

The project follows a **modular architecture** with clear separation of concerns:

1. **Readers Layer** (`readers/`)
   - Responsible for extracting raw text from different document formats
   - Each reader is independent and can be used standalone
   - Handles file validation and error reporting

2. **Processing Layer** (`processing/`)
   - Cleans and normalizes extracted text
   - Removes excessive whitespace and standardizes formatting
   - Prepares text for chunking

3. **Chunking Layer** (`chunking/`)
   - Splits text into manageable chunks using intelligent algorithms
   - Maintains context with configurable overlap
   - Uses recursive character splitting for natural breaks

4. **Configuration Layer** (`config/`)
   - Centralizes all project settings
   - Easy to modify without changing code
   - Single source of truth for configuration

5. **Logging Layer** (`logging_config/`)
   - Provides centralized logging across all modules
   - Dual output: console and file
   - Easy to trace errors and monitor execution

### Code Organization Principles

- **Single Responsibility**: Each module has one clear purpose
- **Dependency Injection**: Functions accept dependencies as parameters
- **Type Hints**: All public functions include type annotations
- **Error Handling**: Explicit error types with descriptive messages
- **Logging**: Strategic logging at key points for debugging
- **Modularity**: Easy to add new readers or processors

### Development Workflow

```
1. Input Document → 2. Reader → 3. Text Cleaner → 4. Text Chunker → 5. Output
                         ↓              ↓                 ↓
                      Logger        Logger            Logger
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Virtual environment (recommended)

### Setup Steps

```bash
# Clone or download the project
cd document_reader

# Create and activate virtual environment
python -m venv venv

# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Dependencies

```
pdfplumber>=0.10.0          # PDF text extraction
python-docx>=1.1.0          # DOCX text extraction
langchain-text-splitters>=0.2.0  # Intelligent text chunking
```

## Configuration

### Basic Configuration

Edit `config/settings.py` to customize behavior:

| Setting | Default | Description |
|---------|---------|-------------|
| `CHUNK_SIZE` | 1000 | Maximum characters per chunk |
| `CHUNK_OVERLAP` | 200 | Overlapping characters between chunks |
| `BASE_DIR` | `data/input/` | Input documents directory |
| `OUTPUT_DIR` | `data/output/` | Processed output directory |
| `MAX_PREVIEW_CHARS` | 500 | Characters shown in preview |
| `SUPPORTED_FORMATS` | `['.pdf', '.docx']` | Allowed file extensions |

### Logging Configuration

The logging system is configured in `logging_config/logger.py`:

- **Console Output**: INFO level and above (user-friendly)
- **File Output**: DEBUG level and above (detailed)
- **Log File Location**: `logs/document_reader_YYYYMMDD.log`
- **Log Format**: `TIMESTAMP | LEVEL | MODULE | MESSAGE`

## Usage

### Command Line Interface

```bash
# Process all sample documents in data/input/
python main.py

# Process a specific PDF file
python main.py --file data/input/sample.pdf

# Process with chunk information displayed
python main.py --file data/input/sample.docx --chunks

# Process any file with full path
python main.py --file /path/to/your/document.pdf --chunks
```

### Python API

#### Basic Usage

```python
from readers.pdf_reader import read_pdf
from readers.docx_reader import read_docx
from processing.text_cleaner import process_text
from chunking.text_splitter import chunk_text

# Extract text from PDF
raw_text = read_pdf("data/input/sample.pdf")
print(f"Extracted {len(raw_text)} characters")

# Clean the text
cleaned_text = process_text(raw_text)
print(f"Cleaned to {len(cleaned_text)} characters")

# Create chunks
chunks = chunk_text(cleaned_text, chunk_size=1000, chunk_overlap=200)
print(f"Created {len(chunks)} chunks")
```

#### Advanced Usage - Process Multiple Documents

```python
from pathlib import Path
from readers.pdf_reader import read_pdf
from readers.docx_reader import read_docx
from processing.text_cleaner import process_text
from chunking.text_splitter import chunk_text

def process_directory(directory: str, chunk_size: int = 1000):
    """Process all documents in a directory."""
    results = []
    
    for file_path in Path(directory).glob("*"):
        if file_path.suffix.lower() == '.pdf':
            text = read_pdf(str(file_path))
        elif file_path.suffix.lower() == '.docx':
            text = read_docx(str(file_path))
        else:
            continue
        
        cleaned = process_text(text)
        chunks = chunk_text(cleaned, chunk_size=chunk_size)
        
        results.append({
            'filename': file_path.name,
            'chunks': chunks,
            'total_chars': len(cleaned)
        })
    
    return results

# Use the function
docs = process_directory("data/input/")
for doc in docs:
    print(f"{doc['filename']}: {len(doc['chunks'])} chunks, {doc['total_chars']} chars")
```

#### Integration with Vector Databases

```python
from readers.pdf_reader import read_pdf
from processing.text_cleaner import process_text
from chunking.text_splitter import chunk_text

# Process document
text = read_pdf("research_paper.pdf")
cleaned = process_text(text)
chunks = chunk_text(cleaned, chunk_size=512, chunk_overlap=50)

# Prepare for embedding (pseudo-code)
for i, chunk in enumerate(chunks):
    # Generate embedding using your preferred model
    # embedding = embedding_model.encode(chunk)
    
    # Store in vector database
    # vector_db.add(
    #     id=f"doc_chunk_{i}",
    #     text=chunk,
    #     embedding=embedding,
    #     metadata={'source': 'research_paper.pdf', 'chunk_id': i}
    # )
    pass
```

## API Reference

### `readers.pdf_reader.read_pdf(file_path: str) -> str`

Extracts text from a PDF file with comprehensive logging.

**Parameters:**
- `file_path` (str): Path to the PDF file

**Returns:**
- str: Extracted text content

**Raises:**
- `FileNotFoundError`: If the PDF file doesn't exist
- `ValueError`: If the PDF is corrupted or contains no extractable text

**Logging:**
- INFO: File opening, successful extraction
- ERROR: File not found, extraction errors

---

### `readers.docx_reader.read_docx(file_path: str) -> str`

Extracts text from a DOCX file with paragraph preservation.

**Parameters:**
- `file_path` (str): Path to the DOCX file

**Returns:**
- str: Extracted text content with paragraphs separated by newlines

**Raises:**
- `FileNotFoundError`: If the DOCX file doesn't exist
- `ValueError`: If the DOCX is corrupted or contains no text

**Logging:**
- INFO: File opening, paragraph count, successful extraction
- ERROR: File not found, extraction errors

---

### `processing.text_cleaner.process_text(raw_text: str) -> str`

Cleans and normalizes extracted text.

**Parameters:**
- `raw_text` (str): Raw text to clean

**Returns:**
- str: Cleaned text with normalized whitespace

**Behavior:**
- Normalizes line endings to `\n`
- Reduces multiple consecutive newlines to double newlines
- Reduces multiple spaces/tabs to single spaces
- Strips leading and trailing whitespace

**Logging:**
- INFO: Start and completion of cleanup
- WARNING: Empty text input

---

### `chunking.text_splitter.chunk_text(text: str, chunk_size: int = 1000, chunk_overlap: int = 200) -> List[str]`

Splits text into manageable chunks with overlap.

**Parameters:**
- `text` (str): Text to split into chunks
- `chunk_size` (int): Maximum characters per chunk (default: 1000)
- `chunk_overlap` (int): Number of overlapping characters (default: 200)

**Returns:**
- List[str]: List of text chunks

**Behavior:**
- Uses recursive character splitting for natural breaks
- Attempts to split on: paragraphs (`\n\n`), sentences (`. `), then spaces
- Maintains overlap to preserve context between chunks

**Logging:**
- INFO: Chunking parameters, total chunks created

---

## Logging System

### Log Levels

- **INFO**: Normal operations, milestones, success messages
- **WARNING**: Non-critical issues (e.g., empty input)
- **ERROR**: Failures that prevent processing
- **DEBUG**: Detailed execution information (file logs only)

### Log Files

Logs are automatically created in the `logs/` directory:
- **Filename format**: `document_reader_YYYYMMDD.log`
- **Location**: `logs/document_reader_20240101.log`
- **Content**: Detailed execution logs with timestamps

### Viewing Logs

```bash
# View today's log
cat logs/document_reader_$(date +%Y%m%d).log

# View in real-time
tail -f logs/document_reader_$(date +%Y%m%d).log

# Search for errors
grep ERROR logs/document_reader_*.log

# View with context
grep -A 5 ERROR logs/document_reader_*.log
```

## Development Guide

### Adding a New Reader

1. Create a new file in `readers/` (e.g., `txt_reader.py`)
2. Implement the reader function with proper error handling
3. Add logging statements at key points
4. Update `readers/__init__.py` to export the function
5. Add the file extension to `SUPPORTED_FORMATS` in `config/settings.py`

**Example:**

```python
from pathlib import Path
from logging_config.logger import logger

def read_txt(file_path: str) -> str:
    """Extract text from a TXT file."""
    logger.info("Reading TXT file: %s", file_path)
    
    path = Path(file_path)
    if not path.exists():
        logger.error("TXT file not found: %s", file_path)
        raise FileNotFoundError(f"TXT not found: {file_path}")
    
    try:
        with open(path, 'r', encoding='utf-8') as f:
            text = f.read()
        logger.info("Successfully read TXT file: %s", file_path)
        return text
    except Exception as e:
        logger.error("Error reading TXT %s: %s", file_path, str(e))
        raise ValueError(f"Error reading TXT {file_path}: {str(e)}")
```

### Adding a New Text Processor

1. Create a new function in `processing/text_cleaner.py` or a new file
2. Add type hints and docstrings
3. Include logging for tracking
4. Export from `processing/__init__.py`

**Example:**

```python
import re
from logging_config.logger import logger

def remove_urls(text: str) -> str:
    """Remove URLs from text."""
    logger.info("Removing URLs from text")
    url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
    cleaned = re.sub(url_pattern, '', text)
    logger.info("URL removal complete")
    return cleaned
```

### Testing

```bash
# Place test documents in data/input/
# - sample.pdf (for PDF testing)
# - sample.docx (for DOCX testing)

# Run basic test
python main.py --chunks

# Test specific file
python main.py --file data/input/test_document.pdf --chunks

# Check logs for any errors
grep ERROR logs/document_reader_*.log
```

### Best Practices

1. **Always use type hints** for function parameters and return values
2. **Add docstrings** to all public functions
3. **Log at appropriate levels**: INFO for milestones, ERROR for failures
4. **Handle exceptions explicitly** and provide meaningful error messages
5. **Keep functions focused** on a single responsibility
6. **Use configuration** for values that might change
7. **Write defensive code** - validate inputs before processing

## Troubleshooting

### Common Issues

**Issue: `ModuleNotFoundError: No module named 'pdfplumber'`**
```bash
# Solution: Install dependencies
pip install -r requirements.txt
```

**Issue: `FileNotFoundError: PDF not found`**
```bash
# Solution: Check file path and ensure file exists
ls -la data/input/
python main.py --file "data/input/sample.pdf"
```

**Issue: `ValueError: No text could be extracted from PDF`**
- The PDF may be image-based (scanned) without OCR
- Consider using OCR tools like `pytesseract` for scanned documents
- Check logs for detailed error information

**Issue: Chunks are too small or too large**
```python
# Solution: Adjust chunk_size in config/settings.py
CHUNK_SIZE = 2000  # Increase for larger chunks
CHUNK_OVERLAP = 400  # Adjust overlap accordingly
```

### Debug Mode

To enable detailed logging:

1. Modify `logging_config/logger.py` to set console handler to DEBUG level
2. Check log files in `logs/` directory for detailed execution traces
3. Use `grep` to search for specific errors or patterns

```bash
# View all DEBUG messages
grep DEBUG logs/document_reader_*.log

# View execution flow for a specific file
grep "sample.pdf" logs/document_reader_*.log
```