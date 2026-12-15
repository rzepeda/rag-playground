from unittest.mock import create_autospec
from subprocess import Popen

def child(exit_code=None):
    process = create_autospec(Popen,instance=True,spec_set=True)
    process.poll.return_value = exit_code
    return process
