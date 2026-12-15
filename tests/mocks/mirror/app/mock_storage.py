from unittest.mock import create_autospec
from app import storage

def list_corpora():
    return create_autospec(storage.list_corpora, return_value=[])

def connection():
    return create_autospec(storage.connection)
