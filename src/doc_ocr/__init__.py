"""doc_ocr: Document OCR flow using openbharatocr for Indian government documents."""

from doc_ocr.extractor import extract, resolve_document_type
from doc_ocr.types import DOCUMENT_TYPE_LABELS, DocumentType

__all__ = [
    "extract",
    "resolve_document_type",
    "DocumentType",
    "DOCUMENT_TYPE_LABELS",
]
