import pytest
from app import entrypoint
from tests.mocks.mirror.app.mock_entrypoint import child

@pytest.fixture(autouse=True)
def reset(monkeypatch):
    monkeypatch.setattr(entrypoint,"children",[])
    monkeypatch.setattr(entrypoint,"stopping",False)
    monkeypatch.setattr(entrypoint.signal,"signal",lambda *args: None)

@pytest.mark.parametrize("failed",[0,1])
def test_either_child_failure_terminates_survivor(monkeypatch,failed):
    processes = [child(1 if i == failed else None) for i in range(2)]
    iterator = iter(processes)
    monkeypatch.setattr(entrypoint.subprocess,"Popen",lambda *args: next(iterator))
    assert entrypoint.main() == 1
    processes[1-failed].terminate.assert_called_once()
    for process in processes:
        process.wait.assert_called_once_with(timeout=5)

def test_intentional_stop_signals_both():
    processes = [child(),child()]
    entrypoint.children.extend(processes)
    entrypoint.stop(None,None)
    assert entrypoint.stopping
    for process in processes:
        process.terminate.assert_called_once()
