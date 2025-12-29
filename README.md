# Document Reader and Chunking System

## About

The Document Reader and Chunking System is a production-ready Python solution that:

- 📄 **Extracts text** from PDF files using `pdfplumber` with robust error handling
- 📝 **Extracts text** from DOCX files using `python-docx` with paragraph preservation
- 🧹 **Preprocesses text** to clean and normalize extracted content
- ✂️ **Chunks text intelligently** using `langchain-text-splitters` with configurable overlap
- 🔧 **Provides CLI interface** for easy document processing
- 🎯 **Offers flexible API** for integration into larger systems

## Key Features

- ✅ **Multi-format support**: PDF and DOCX files
- ✅ **Smart text chunking**: Maintains context with configurable overlap
- ✅ **Robust error handling**: Comprehensive validation and informative error messages
- ✅ **Clean architecture**: Modular design with separation of concerns
- ✅ **Command-line interface**: Process documents without writing code
- ✅ **Python API**: Programmatic access for integration
- ✅ **Type hints**: Full type annotations for better IDE support
- ✅ **Configurable**: Customize chunk sizes, paths, and behavior

## Implementation Flow

### 1. Environment & Library Setup
- Install Python 3.8+ (Anaconda/Miniconda recommended)
- Set up a virtual environment for dependency isolation
- Install necessary document reading libraries (`pdfplumber`, `python-docx`)
- Install text processing library (`langchain-text-splitters`)

### 2. Document Reader Implementation
- Implement PDF text extraction using `pdfplumber` with page-by-page processing
- Implement DOCX text extraction using `python-docx` with paragraph handling
- Add comprehensive error handling for missing files and corrupted documents

### 3. Text Preprocessing
- Remove inconsistent line breaks and normalize whitespace
- Clean up excessive newlines while preserving paragraph structure
- Strip leading/trailing whitespace for clean output

### 4. Text Chunking
- Split processed text into manageable chunks using recursive character splitting
- Configure chunk size and overlap to maintain context between chunks
- Use intelligent separators (paragraphs, sentences, spaces) for natural breaks

### 5. Output & Integration
- Display processed chunks with statistics and previews
- Prepare data structure for downstream applications
- Enable easy integration with embedding models and vector databases

## Project Structure

```
document_reader/
├── chunking/                    # Text chunking modules
│   ├── __init__.py
│   └── text_splitter.py        # Text splitting logic
├── config/                      # Configuration module
│   ├── __init__.py
│   └── settings.py             # Project settings and constants
├── data/                        # Data directory
│   ├── input/                  # Place your documents here
│   └── output/                 # Processed output location
├── processing/                  # Text processing modules
│   ├── __init__.py
│   └── text_chunker.py         # Text cleaning utilities
│   └── text_cleaner.py         # Text cleaning utilities
├── readers/                     # Document reading modules
│   ├── __init__.py
│   └── docx_reader.py          # DOCX extraction logic
│   ├── pdf_reader.py           # PDF extraction logic
├── main.py                      # CLI entry point
├── README.md                    # This file
├── requirements.txt             # Python dependencies
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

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

## Configuration

Customize the system by editing `config/settings.py`:

| Setting | Default | Description |
|---------|---------|-------------|
| `CHUNK_SIZE` | 1000 | Maximum characters per chunk |
| `CHUNK_OVERLAP` | 200 | Overlapping characters between chunks |
| `BASE_DIR` | `data/input/` | Input documents directory |
| `OUTPUT_DIR` | `data/output/` | Processed output directory |
| `MAX_PREVIEW_CHARS` | 500 | Characters shown in preview |
| `SUPPORTED_FORMATS` | `['.pdf', '.docx']` | Allowed file extensions |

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

## API Reference

### `readers.pdf_reader.read_pdf(file_path: str) -> str`
Extracts text from a PDF file.

**Parameters:**
- `file_path` (str): Path to the PDF file

**Returns:**
- str: Extracted text content

**Raises:**
- `FileNotFoundError`: If the PDF file doesn't exist
- `ValueError`: If the PDF is corrupted or contains no extractable text

### `readers.docx_reader.read_docx(file_path: str) -> str`
Extracts text from a DOCX file.

**Parameters:**
- `file_path` (str): Path to the DOCX file

**Returns:**
- str: Extracted text content with paragraphs separated by newlines

**Raises:**
- `FileNotFoundError`: If the DOCX file doesn't exist
- `ValueError`: If the DOCX is corrupted or contains no text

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

## Testing

```bash
# Place test documents in data/input/
# Create sample.pdf and sample.docx for testing

# Run basic test
python main.py --chunks

# Test specific file
python main.py --file data/input/test_document.pdf --chunks
```
