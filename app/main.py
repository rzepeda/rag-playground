"""HTTP adapter; authentication happens at the trusted tunnel boundary."""
from fastapi import Depends, FastAPI, File, Form, UploadFile
from fastapi.responses import FileResponse
from pathlib import Path

from app.security import require_identity
from app import storage

app = FastAPI(title="RAG Playground", docs_url=None, redoc_url=None, openapi_url=None)
STATIC = Path(__file__).parent / "static"

@app.get("/")
def home(identity: str = Depends(require_identity)):
    return FileResponse(STATIC / "index.html", headers={"Cache-Control": "no-store"})

@app.get("/assets/app.js")
def script(identity: str = Depends(require_identity)):
    return FileResponse(STATIC / "app.js", media_type="text/javascript")

@app.get("/assets/http.js")
def http_client(identity: str = Depends(require_identity)):
    return FileResponse(STATIC / "http.js", media_type="text/javascript")

@app.get("/assets/style.css")
def styles(identity: str = Depends(require_identity)):
    return FileResponse(STATIC / "style.css", media_type="text/css")

@app.get("/health")
def health(identity: str = Depends(require_identity)):
    return {"status": "serving"}

@app.get("/api/me")
def me(identity: str = Depends(require_identity)):
    return {"email": identity}

@app.get("/api/corpora")
def corpora(identity: str = Depends(require_identity)):
    return storage.list_corpora()

@app.post("/api/corpora", status_code=201)
def create_corpus(name: str = Form(...), files: list[UploadFile] = File(...),
                  identity: str = Depends(require_identity)):
    return storage.register_corpus(name, storage.validate_documents(files), identity)
