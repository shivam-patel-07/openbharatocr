"""Unit tests for doc_ocr extractor."""

from pathlib import Path
from unittest.mock import patch

import pytest

from doc_ocr import DocumentType, extract, resolve_document_type

# Use a temp dir under project or system temp for test files
TEST_DIR = Path(__file__).resolve().parent / "tmp"
TEST_DIR.mkdir(exist_ok=True)


class TestResolveDocumentType:
    def test_enum_passthrough(self):
        assert resolve_document_type(DocumentType.PAN_CARD) == DocumentType.PAN_CARD

    def test_enum_value_string(self):
        assert resolve_document_type("pan_card") == DocumentType.PAN_CARD
        assert resolve_document_type("aadhaar_front") == DocumentType.AADHAAR_FRONT

    def test_label_string(self):
        assert resolve_document_type("Aadhaar Front") == DocumentType.AADHAAR_FRONT
        assert resolve_document_type("PAN Card") == DocumentType.PAN_CARD
        assert resolve_document_type("passport front") == DocumentType.PASSPORT_FRONT

    def test_unknown_raises(self):
        with pytest.raises(ValueError, match="Unknown document type"):
            resolve_document_type("invalid_type")


class TestExtract:
    @patch("doc_ocr.extractor._get_openbharatocr")
    def test_file_not_found_returns_error(self, mock_get_ob):
        result = extract(DocumentType.PAN_CARD, "/nonexistent/image.jpg")
        assert "error" in result
        assert "not found" in result["error"].lower() or "file" in result["error"].lower()
        mock_get_ob.assert_not_called()

    @patch("doc_ocr.extractor._get_openbharatocr")
    def test_pan_card_calls_pan_with_path(self, mock_get_ob):
        mock_ob = mock_get_ob.return_value
        mock_ob.pan.return_value = {"name": "Test", "pan_number": "ABCDE1234F"}

        path = TEST_DIR / "doc_ocr_test_dummy.txt"
        path.write_text("dummy")
        try:
            result = extract(DocumentType.PAN_CARD, str(path))
            assert result == {"name": "Test", "pan_number": "ABCDE1234F"}
            mock_ob.pan.assert_called_once()
            call_path = mock_ob.pan.call_args[0][0]
            assert "doc_ocr_test_dummy.txt" in call_path
        finally:
            if path.exists():
                path.unlink()

    @patch("doc_ocr.extractor._get_openbharatocr")
    def test_aadhaar_front_calls_front_aadhaar(self, mock_get_ob):
        mock_ob = mock_get_ob.return_value
        mock_ob.front_aadhaar.return_value = {"Full Name": "X", "Aadhaar Number": "1234 5678 9012"}

        path = TEST_DIR / "doc_ocr_test_dummy2.txt"
        path.write_text("dummy")
        try:
            result = extract(DocumentType.AADHAAR_FRONT, str(path))
            assert result["Full Name"] == "X"
            mock_ob.front_aadhaar.assert_called_once()
        finally:
            if path.exists():
                path.unlink()

    @patch("doc_ocr.extractor._get_openbharatocr")
    def test_document_type_string_resolved(self, mock_get_ob):
        mock_ob = mock_get_ob.return_value
        mock_ob.driving_licence.return_value = {"name": "Driver", "license_number": "DL123"}

        path = TEST_DIR / "doc_ocr_test_dummy3.txt"
        path.write_text("dummy")
        try:
            result = extract("Driving License", str(path))
            assert result == {"name": "Driver", "license_number": "DL123"}
            mock_ob.driving_licence.assert_called_once()
        finally:
            if path.exists():
                path.unlink()

    @patch("doc_ocr.extractor._get_openbharatocr")
    def test_library_exception_returns_error(self, mock_get_ob):
        mock_ob = mock_get_ob.return_value
        mock_ob.pan.side_effect = RuntimeError("OCR failed")

        path = TEST_DIR / "doc_ocr_test_dummy4.txt"
        path.write_text("dummy")
        try:
            result = extract(DocumentType.PAN_CARD, str(path))
            assert "error" in result
            assert "OCR failed" in result["error"]
        finally:
            if path.exists():
                path.unlink()
