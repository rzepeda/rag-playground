from fastapi.testclient import TestClient
from app.main import app

def test_rejected_upload_does_not_write(monkeypatch, tmp_path):
    key = "a"*40
    origin = "https://dev.example.com"
    monkeypatch.setenv("PLAYGROUND_ORIGIN_KEY", key)
    monkeypatch.setenv("PLAYGROUND_PUBLIC_ORIGIN", origin)
    monkeypatch.setenv("PLAYGROUND_DATA_DIR", str(tmp_path))
    response = TestClient(app).post("/api/corpora", headers={
        "X-Playground-Origin-Key":key, "X-Playground-Verified-Email":"test@example.com", "Origin":origin
    }, data={"name":"fixture"}, files={"files":("bad.txt",b"\xff","text/plain")})
    assert response.status_code == 422
    assert not list(tmp_path.iterdir())
