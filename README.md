# doc-ocr

Document OCR flow using [openbharatocr](https://github.com/essentiasoftserv/openbharatocr) for Indian government documents. Given a document type and an image path, extracts structured text/fields.

## Supported document types

- Aadhaar Front, Aadhaar Back  
- Driving License  
- PAN Card  
- Passport Front, Passport Back  
- Voter ID Front, Voter ID Back  

## Installation

```bash
pip install -e .
```

Requires **Python 3.8+**.

### System dependencies

openbharatocr may require system-level dependencies depending on the document type:

- **Tesseract OCR** for PAN, Passport (and others using pytesseract). Install e.g.:
  - Ubuntu/Debian: `sudo apt-get install tesseract-ocr`
  - macOS: `brew install tesseract`
- **PaddleOCR** is used for Aadhaar and Voter ID; the library will pull Python deps. See [openbharatocr](https://github.com/essentiasoftserv/openbharatocr) for full prerequisites.

## Usage

```python
from doc_ocr import extract, DocumentType

# By enum
result = extract(DocumentType.PAN_CARD, "path/to/pan.jpg")
# e.g. {"name": "...", "father_name": "...", "dob": "...", "pan_number": "..."}

# By label
result = extract("Aadhaar Front", "path/to/aadhaar_front.jpg")

# On error (missing file or OCR failure), result contains an "error" key:
# {"error": "File not found or not a file: ..."}
```

### CLI

```bash
python -m doc_ocr --type "PAN Card" --path /path/to/pan.jpg
```

Output is JSON (extracted fields or `{"error": "..."}`).

## Development

```bash
pip install -e ".[dev]"
pytest tests/
```

## License

See project license. This project depends on openbharatocr (Apache 2.0).
