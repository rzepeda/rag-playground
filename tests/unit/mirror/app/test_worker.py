import pytest
from app import worker
from tests.mocks.mirror.app.mock_worker import database_session

@pytest.fixture(autouse=True)
def config(monkeypatch):
    monkeypatch.setenv("DATABASE_URL","fake")
    monkeypatch.setenv("PLAYGROUND_WORKER_LOCK_KEY","123")
    monkeypatch.setattr(worker,"running",True)

def test_lock_refusal_never_recovers(monkeypatch):
    db, cursor = database_session((False,))
    monkeypatch.setattr(worker.psycopg,"connect",lambda *a,**kw: db)
    with pytest.raises(RuntimeError,match="Another worker"):
        worker.run()
    cursor.execute.assert_called_once_with("SELECT pg_try_advisory_lock(%s)",(123,))

def test_recovery_only_after_lock(monkeypatch):
    db,cursor = database_session((True,),(1,))
    monkeypatch.setattr(worker.psycopg,"connect",lambda *a,**kw: db)
    monkeypatch.setattr(worker.time,"sleep",lambda _: worker.terminate(None,None))
    worker.run()
    calls = cursor.execute.call_args_list
    assert calls[0].args[0].startswith("SELECT pg_try_advisory_lock")
    assert "WHERE status = 'running'" in calls[1].args[0]
    assert "status = 'interrupted'" in calls[1].args[0]
    assert calls[2].args == ("SELECT 1",)

def test_lost_session_stops_worker(monkeypatch):
    db,cursor = database_session((True,),(0,))
    monkeypatch.setattr(worker.psycopg,"connect",lambda *a,**kw: db)
    with pytest.raises(RuntimeError,match="Lost database session"):
        worker.run()
    assert cursor.execute.call_count == 3

def test_terminate():
    worker.terminate(None,None)
    assert worker.running is False
