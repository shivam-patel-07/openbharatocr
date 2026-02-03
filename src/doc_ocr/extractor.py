"""Document-type to openbharatocr extractor mapping and single entry point."""

from __future__ import annotations

import os
from typing import Any, Union

from doc_ocr.types import DOCUMENT_TYPE_LABELS, DocumentType, LABEL_TO_TYPE

# Lazy import to avoid loading openbharatocr until extract is called
_openbharatocr = None


def _get_openbharatocr():
    global _openbharatocr
    if _openbharatocr is None:
        import openbharatocr as ob
        _openbharatocr = ob
    return _openbharatocr


_EXTRACTOR_MAP: dict[DocumentType, str] = {
    DocumentType.AADHAAR_FRONT: "front_aadhaar",
    DocumentType.AADHAAR_BACK: "back_aadhaar",
    DocumentType.DRIVING_LICENSE: "driving_licence",
    DocumentType.PAN_CARD: "pan",
    DocumentType.PASSPORT_FRONT: "passport",
    DocumentType.PASSPORT_BACK: "passport",
    DocumentType.VOTER_ID_FRONT: "voter_id_front",
    DocumentType.VOTER_ID_BACK: "voter_id_back",
}


def resolve_document_type(value: Union[DocumentType, str]) -> DocumentType:
    """Resolve a string (label or enum value) to DocumentType."""
    if isinstance(value, DocumentType):
        return value
    key = str(value).strip().lower().replace(" ", "_")
    if key in LABEL_TO_TYPE:
        return LABEL_TO_TYPE[key]
    try:
        return DocumentType(key)
    except ValueError:
        labels = ", ".join(DOCUMENT_TYPE_LABELS.values())
        raise ValueError(f"Unknown document type: {value!r}. Valid: {labels}")


def extract(
    document_type: Union[DocumentType, str],
    file_path: str,
) -> dict[str, Any]:
    """
    Extract text/fields from a document image based on document type.

    Args:
        document_type: DocumentType enum or string (e.g. "Aadhaar Front", "pan_card").
        file_path: Path to the image file.

    Returns:
        Dict of extracted fields from openbharatocr. Keys depend on document type.
        On error, returns {"error": "message"}.
    """
    doc_type = resolve_document_type(document_type)

    path = os.path.abspath(os.path.expanduser(file_path))
    if not os.path.isfile(path):
        return {"error": f"File not found or not a file: {path}"}

    ob = _get_openbharatocr()
    func_name = _EXTRACTOR_MAP[doc_type]
    extractor_func = getattr(ob, func_name)

    try:
        result = extractor_func(path)
        if not isinstance(result, dict):
            return {"error": f"Unexpected result type from {func_name}: {type(result)}"}
        return result
    except FileNotFoundError as e:
        return {"error": str(e)}
    except Exception as e:
        return {"error": str(e)}
