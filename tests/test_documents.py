from io import BytesIO
from unittest import TestCase
from fastapi import HTTPException, UploadFile
from app.storage import validate_documents

class DocumentTests(TestCase):
    def test_valid_text(self):
        rows = validate_documents([UploadFile(filename="story.txt", file=BytesIO(b"hello"))])
        self.assertEqual(rows[0][:2], ("story.txt", b"hello"))

    def test_invalid_utf8(self):
        with self.assertRaises(HTTPException):
            validate_documents([UploadFile(filename="bad.txt", file=BytesIO(b"\xff"))])

    def test_duplicate_names(self):
        files = [UploadFile(filename=name, file=BytesIO(b"yes")) for name in ("A.txt", "a.txt")]
        with self.assertRaises(HTTPException):
            validate_documents(files)

    def test_oversize(self):
        from unittest.mock import patch
        with patch.dict("os.environ", {"PLAYGROUND_MAX_FILE_BYTES": "4"}):
            with self.assertRaises(HTTPException):
                validate_documents([UploadFile(filename="big.txt", file=BytesIO(b"12345"))])
