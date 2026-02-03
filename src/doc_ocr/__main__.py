"""CLI entry point: document type + file path -> JSON result."""

from __future__ import annotations

import argparse
import json
import sys

from doc_ocr import DOCUMENT_TYPE_LABELS, extract


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extract text from Indian government document images using openbharatocr."
    )
    parser.add_argument(
        "--type",
        "-t",
        dest="document_type",
        required=True,
        help="Document type. Valid: %s"
        % ", ".join(repr(l) for l in DOCUMENT_TYPE_LABELS.values()),
    )
    parser.add_argument(
        "--path",
        "-p",
        dest="file_path",
        required=True,
        help="Path to the document image file.",
    )
    args = parser.parse_args()

    result = extract(args.document_type, args.file_path)
    print(json.dumps(result, indent=2))
    if "error" in result:
        sys.exit(1)


if __name__ == "__main__":
    main()
