"""Supervisor exits nonzero if either child fails, so Docker restarts both."""
import os
import signal
import subprocess
import sys
import time

children = []
stopping = False

def stop(_signum, _frame):
    global stopping
    stopping = True
    for child in children:
        if child.poll() is None:
            child.terminate()

def main():
    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)
    children.extend([
        subprocess.Popen([sys.executable, "-m", "uvicorn", "app.main:app",
                          "--host", "0.0.0.0", "--port", "8000"]),
        subprocess.Popen([sys.executable, "-m", "app.worker"]),
    ])
    try:
        while True:
            if stopping:
                return 0
            if any(child.poll() is not None for child in children):
                return 1
            time.sleep(0.25)
    finally:
        for child in children:
            if child.poll() is None:
                child.terminate()
        for child in children:
            try:
                child.wait(timeout=5)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait()

if __name__ == "__main__":
    sys.exit(main())
