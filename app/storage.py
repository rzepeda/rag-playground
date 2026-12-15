"""Application-owned PostgreSQL metadata; never access RAG Factory databases."""
import hashlib
import os
from pathlib import Path
from uuid import uuid4

import psycopg
from fastapi import HTTPException, UploadFile

MAX_FILES = 20

def connection():
    dsn = os.getenv("DATABASE_URL")
    if not dsn:
        raise HTTPException(503, "Application database not configured")
    return psycopg.connect(dsn)

def validate_filename(value: str | None) -> str:
    if not value or value in {".", ".."} or len(value) > 128:
        raise HTTPException(422, "Invalid document filename")
    if "/" in value or "\\" in value or "\x00" in value or value != Path(value).name:
        raise HTTPException(422, "Invalid document filename")
    if not value.lower().endswith(".txt"):
        raise HTTPException(422, "Only UTF-8 .txt files are supported")
    return value

def validate_documents(files: list[UploadFile]) -> list[tuple[str, bytes, str]]:
    max_bytes = int(os.getenv("PLAYGROUND_MAX_FILE_BYTES", "1048576"))
    if max_bytes < 1 or not 1 <= len(files) <= MAX_FILES:
        raise HTTPException(422, "Invalid document count or file limit")
    result = []
    names = set()
    for item in files:
        filename = validate_filename(item.filename)
        if filename.casefold() in names:
            raise HTTPException(422, "Duplicate document filename")
        names.add(filename.casefold())
        data = item.file.read(max_bytes + 1)
        if not data or len(data) > max_bytes:
            raise HTTPException(413, "Empty or oversized document")
        try:
            data.decode("utf-8", errors="strict")
        except UnicodeDecodeError:
            raise HTTPException(422, "Source must be UTF-8") from None
        if b"\x00" in data:
            raise HTTPException(422, "Binary content is not allowed")
        result.append((filename, data, hashlib.sha256(data).hexdigest()))
    return result

def corpus_root() -> Path:
    raw = os.getenv("PLAYGROUND_DATA_DIR", "")
    if not raw or not Path(raw).is_absolute():
        raise HTTPException(503, "Persistent data directory not configured")
    root = Path(raw) / "corpora"
    root.mkdir(parents=True, exist_ok=True)
    return root

def register_corpus(name: str, files: list[tuple[str, bytes, str]], owner: str) -> dict:
    if not 1 <= len(name.strip()) <= 120:
        raise HTTPException(422, "Corpus name must be 1-120 characters")
    corpus_id, revision_id = str(uuid4()), str(uuid4())
    root = corpus_root()
    destination = root / corpus_id
    destination.mkdir(mode=0o700)
    try:
        # Opaque paths: never use untrusted document names as filesystem paths.
        document_rows = []
        for filename, data, digest in files:
            document_id = str(uuid4())
            relative = f"{corpus_id}/{document_id}.txt"
            (destination / f"{document_id}.txt").write_bytes(data)
            document_rows.append((document_id, revision_id, filename, digest, len(data), relative))
        with connection() as db:
            with db.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO corpus (id, name, created_by) VALUES (%s, %s, %s)",
                    (corpus_id, name.strip(), owner),
                )
                cursor.execute(
                    "INSERT INTO corpus_revision (id, corpus_id, revision_number) VALUES (%s, %s, 1)",
                    (revision_id, corpus_id),
                )
                cursor.executemany(
                    "INSERT INTO source_document (id, revision_id, filename, sha256, size_bytes, storage_path) VALUES (%s, %s, %s, %s, %s, %s)",
                    document_rows,
                )
        return {"id": corpus_id, "name": name.strip(), "revision_id": revision_id,
                "revision": 1, "document_count": len(document_rows)}
    except BaseException:
        for path in destination.iterdir():
            path.unlink()
        destination.rmdir()
        raise

def list_corpora() -> list[dict]:
    with connection() as db, db.cursor() as cursor:
        cursor.execute("""
            SELECT c.id, c.name, r.id, r.revision_number, COUNT(d.id)
            FROM corpus c JOIN corpus_revision r ON r.corpus_id = c.id
            LEFT JOIN source_document d ON d.revision_id = r.id
            GROUP BY c.id, c.name, r.id, r.revision_number
            ORDER BY c.name, r.revision_number DESC
        """)
        return [{"id": str(c), "name": n, "revision_id": str(r),
                 "revision": v, "document_count": count}
                for c, n, r, v, count in cursor.fetchall()]
