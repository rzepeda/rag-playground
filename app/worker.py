"""Single-owner durable worker bootstrap; no engine jobs are dispatched yet."""
import logging
import os
import signal
import time

import psycopg

LOG = logging.getLogger("playground.worker")
running = True

def terminate(_signum, _frame):
    global running
    running = False

def run():
    # A long-lived dedicated session holds the advisory lock.
    dsn = os.environ["DATABASE_URL"]
    lock_key = int(os.environ["PLAYGROUND_WORKER_LOCK_KEY"])
    with psycopg.connect(dsn, autocommit=True) as db:
        with db.cursor() as cursor:
            cursor.execute("SELECT pg_try_advisory_lock(%s)", (lock_key,))
            if not cursor.fetchone()[0]:
                raise RuntimeError("Another worker owns this deployment queue")
            cursor.execute("""
                UPDATE execution_job
                   SET status = 'interrupted', finished_at = now(),
                       error_message = 'Worker restarted before completion'
                 WHERE status = 'running'
            """)
        LOG.info("Worker acquired lock and recovered previously running jobs")
        while running:
            # Maintain lock ownership; pending jobs remain pending until the
            # RAG Factory adapter and execution transaction are implemented.
            with db.cursor() as cursor:
                cursor.execute("SELECT 1")
                if cursor.fetchone()[0] != 1:
                    raise RuntimeError("Lost database session")
            time.sleep(2)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    signal.signal(signal.SIGTERM, terminate)
    signal.signal(signal.SIGINT, terminate)
    run()
