from io import BytesIO
import pytest
from fastapi import UploadFile, HTTPException
from app.storage import validate_filename, validate_documents

@pytest.mark.parametrize("name", ["../x.txt", "/x.txt", "a\\b.txt", "x.pdf", ".."])
def test_invalid_filename(name):
    with pytest.raises(HTTPException):
        validate_filename(name)

def test_valid_filename():
    assert validate_filename("story.txt") == "story.txt"

@pytest.mark.parametrize("data", [b"", b"\xff", b"a\x00b"])
def test_invalid_document(data):
    with pytest.raises(HTTPException):
        validate_documents([UploadFile(filename="a.txt", file=BytesIO(data))])

def test_oversize(monkeypatch):
    monkeypatch.setenv("PLAYGROUND_MAX_FILE_BYTES", "4")
    with pytest.raises(HTTPException):
        validate_documents([UploadFile(filename="a.txt", file=BytesIO(b"12345"))])

def test_duplicate():
    with pytest.raises(HTTPException):
        validate_documents([UploadFile(filename=n, file=BytesIO(b"hello")) for n in ("A.txt", "a.txt")])
