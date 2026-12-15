from fastapi.testclient import TestClient
from app.main import app
from app.security import require_identity
from tests.mocks.mirror.app.mock_main import identity
from tests.mocks.mirror.app.mock_storage import list_corpora
from app import storage

def test_list_routes_to_storage(monkeypatch):
    app.dependency_overrides[require_identity] = identity()
    # FastAPI inspects dependency signatures; use an explicit zero-argument adapter.
    mock_identity = app.dependency_overrides[require_identity]
    app.dependency_overrides[require_identity] = lambda: mock_identity(None)
    target = list_corpora()
    monkeypatch.setattr(storage, "list_corpora", target)
    try:
        response = TestClient(app).get("/api/corpora")
        assert response.status_code == 200
        assert response.json() == []
        target.assert_called_once_with()
    finally:
        app.dependency_overrides.clear()
