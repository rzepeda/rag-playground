"""Real isolated CI PostgreSQL and filesystem; never run against a deployed DB."""
import os
from uuid import uuid4
from fastapi.testclient import TestClient
from app.main import app

def test_corpus_roundtrip(monkeypatch, tmp_path):
    assert os.environ.get("PLAYGROUND_CI_REGRESSION") == "1"
    assert os.environ["DATABASE_URL"] == "postgresql://playground:ci-only@127.0.0.1:5432/playground_ci"
    key = "r"*40
    origin = "https://regression.example.com"
    monkeypatch.setenv("PLAYGROUND_ORIGIN_KEY", key)
    monkeypatch.setenv("PLAYGROUND_PUBLIC_ORIGIN", origin)
    monkeypatch.setenv("PLAYGROUND_DATA_DIR", str(tmp_path))
    headers = {"X-Playground-Origin-Key":key,"X-Playground-Verified-Email":"regression@example.com","Origin":origin}
    name = "fixture-"+str(uuid4())
    with TestClient(app) as client:
        response = client.post("/api/corpora", headers=headers, data={"name":name}, files={"files":("story.txt",b"hello world","text/plain")})
        assert response.status_code == 201, response.text
        result = response.json()
    with TestClient(app) as client:
        assert result in client.get("/api/corpora",headers=headers).json()
    assert [p.read_bytes() for p in tmp_path.rglob("*.txt")] == [b"hello world"]
