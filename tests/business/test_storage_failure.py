from hashlib import sha256
from unittest.mock import patch
import pytest
from app import storage
from tests.mocks.mirror.app.mock_storage import connection

def test_database_failure_removes_unpublished_files(monkeypatch,tmp_path):
    monkeypatch.setenv("PLAYGROUND_DATA_DIR",str(tmp_path))
    connect = connection()
    connect.side_effect = RuntimeError("database unavailable")
    with patch("app.storage.connection",connect):
        with pytest.raises(RuntimeError,match="database unavailable"):
            storage.register_corpus("fixture",[("a.txt",b"hello",sha256(b"hello").hexdigest())],"ci")
    assert not list((tmp_path/"corpora").iterdir())
