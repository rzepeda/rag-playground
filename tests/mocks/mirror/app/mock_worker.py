from unittest.mock import MagicMock

def database_session(*answers):
    cursor = MagicMock(spec_set=["execute","fetchone","__enter__","__exit__"])
    cursor.__enter__.return_value = cursor
    cursor.fetchone.side_effect = answers
    db = MagicMock(spec_set=["cursor","__enter__","__exit__"])
    db.__enter__.return_value = db
    db.cursor.return_value = cursor
    return db, cursor
