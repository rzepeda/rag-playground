from fastapi.testclient import TestClient
from app.main import app

def test_main_security_contract(monkeypatch):
    key = "a" * 40
    monkeypatch.setenv("PLAYGROUND_ORIGIN_KEY", key)
    monkeypatch.setenv("PLAYGROUND_PUBLIC_ORIGIN", "https://dev.example.com")
    client = TestClient(app)
    assert client.get("/api/me").status_code == 403
    assert client.get("/api/me", headers={"X-Playground-Origin-Key":key,"X-Playground-Verified-Email":"test@example.com"}).json() == {"email":"test@example.com"}
