import pytest
from fastapi import HTTPException
from app.security import require_identity
from tests.mocks.mirror.app.mock_security import request

KEY = "x" * 40
ORIGIN = "https://dev.example.com"

@pytest.fixture(autouse=True)
def configure(monkeypatch):
    monkeypatch.setenv("PLAYGROUND_ORIGIN_KEY", KEY)
    monkeypatch.setenv("PLAYGROUND_PUBLIC_ORIGIN", ORIGIN)

def test_valid_identity():
    assert require_identity(request(headers={"x-playground-origin-key":KEY,"x-playground-verified-email":"A@example.com"})) == "a@example.com"

def test_missing_key():
    with pytest.raises(HTTPException) as e:
        require_identity(request(headers={"x-playground-verified-email":"a@example.com"}))
    assert e.value.status_code == 403

def test_csrf():
    with pytest.raises(HTTPException) as e:
        require_identity(request("POST", {"x-playground-origin-key":KEY,"x-playground-verified-email":"a@example.com","origin":"https://evil.example"}))
    assert e.value.status_code == 403

def test_unconfigured(monkeypatch):
    monkeypatch.delenv("PLAYGROUND_ORIGIN_KEY")
    with pytest.raises(HTTPException) as e:
        require_identity(request())
    assert e.value.status_code == 503
