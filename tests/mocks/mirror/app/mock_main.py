from unittest.mock import create_autospec
from app.security import require_identity

def identity():
    return create_autospec(require_identity, return_value="tester@example.com")
