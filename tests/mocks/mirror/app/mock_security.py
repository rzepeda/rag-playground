from unittest.mock import create_autospec
from fastapi import Request

def request(method="GET", headers=None):
    value = create_autospec(Request, instance=True)
    value.method = method
    value.headers = headers or {}
    return value
