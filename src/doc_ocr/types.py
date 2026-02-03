"""Document type enum and display names for the OCR flow."""

from __future__ import annotations

from enum import Enum


class DocumentType(str, Enum):
    """Supported document types for extraction."""

    AADHAAR_FRONT = "aadhaar_front"
    AADHAAR_BACK = "aadhaar_back"
    DRIVING_LICENSE = "driving_license"
    PAN_CARD = "pan_card"
    PASSPORT_FRONT = "passport_front"
    PASSPORT_BACK = "passport_back"
    VOTER_ID_FRONT = "voter_id_front"
    VOTER_ID_BACK = "voter_id_back"


# User-facing labels for CLI or API responses
DOCUMENT_TYPE_LABELS: dict[DocumentType, str] = {
    DocumentType.AADHAAR_FRONT: "Aadhaar Front",
    DocumentType.AADHAAR_BACK: "Aadhaar Back",
    DocumentType.DRIVING_LICENSE: "Driving License",
    DocumentType.PAN_CARD: "PAN Card",
    DocumentType.PASSPORT_FRONT: "Passport Front",
    DocumentType.PASSPORT_BACK: "Passport Back",
    DocumentType.VOTER_ID_FRONT: "Voter ID Front",
    DocumentType.VOTER_ID_BACK: "Voter ID Back",
}

# Reverse: label (normalized) -> DocumentType for resolving user input
LABEL_TO_TYPE: dict[str, DocumentType] = {
    label.lower().replace(" ", "_"): doc_type
    for doc_type, label in DOCUMENT_TYPE_LABELS.items()
}

# Also allow enum value as key
for dt in DocumentType:
    LABEL_TO_TYPE[dt.value] = dt
