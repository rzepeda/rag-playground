"""Real database and real worker; no production resources or doubles."""
import os
import subprocess
import sys
import time
from uuid import uuid4
import psycopg

def test_exclusive_worker_recovery():
    assert os.environ.get("PLAYGROUND_CI_REGRESSION") == "1"
    dsn = os.environ["DATABASE_URL"]
    assert dsn == "postgresql://playground:ci-only@127.0.0.1:5432/playground_ci"
    lock = 123987
    corpus,revision,job,pending = [uuid4() for _ in range(4)]
    env = dict(os.environ,PLAYGROUND_WORKER_LOCK_KEY=str(lock))
    with psycopg.connect(dsn,autocommit=True) as db:
        db.execute("INSERT INTO corpus(id,name,created_by) VALUES (%s,'worker fixture','ci')",(corpus,))
        db.execute("INSERT INTO corpus_revision(id,corpus_id,revision_number) VALUES (%s,%s,1)",(revision,corpus))
        for ident,status in [(job,"running"),(pending,"pending")]:
            db.execute("INSERT INTO execution_job(id,submitted_by,operation,status,corpus_revision_id,mode) VALUES (%s,'ci','index',%s,%s,'fixture')",(ident,status,revision))
        db.execute("SELECT pg_advisory_lock(%s)",(lock,))
        try:
            blocked = subprocess.run([sys.executable,"-m","app.worker"],env=env,capture_output=True,timeout=15)
            assert blocked.returncode != 0
            assert db.execute("SELECT status FROM execution_job WHERE id=%s",(job,)).fetchone()[0]=="running"
        finally:
            db.execute("SELECT pg_advisory_unlock(%s)",(lock,))
        worker = subprocess.Popen([sys.executable,"-m","app.worker"],env=env)
        try:
            deadline = time.monotonic()+10
            while time.monotonic()<deadline:
                assert worker.poll() is None
                if db.execute("SELECT status FROM execution_job WHERE id=%s",(job,)).fetchone()[0]=="interrupted":
                    break
                time.sleep(.1)
            else:
                raise AssertionError("Worker did not recover running job")
            assert db.execute("SELECT status FROM execution_job WHERE id=%s",(pending,)).fetchone()[0]=="pending"
            assert db.execute("SELECT pg_try_advisory_lock(%s)",(lock,)).fetchone()[0] is False
        finally:
            worker.terminate()
            try:
                worker.wait(timeout=10)
            except subprocess.TimeoutExpired:
                worker.kill()
                worker.wait()
        assert worker.returncode == 0
