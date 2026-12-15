"""Identity is asserted only by the validated tunnel + trusted proxy boundary.

The operator MUST overwrite X-Playground-Origin-Key and X-Playground-Verified-Email
at the proxy. Client-supplied variants are not trustworthy.
"""
import hmac
import os
from urllib.parse import urlsplit

from fastapi import HTTPException, Request

SAFE_METHODS = {"GET", "HEAD", "OPTIONS"}

def require_identity(request: Request) -> str:
    secret = os.getenv("PLAYGROUND_ORIGIN_KEY", "")
    public_origin = os.getenv("PLAYGROUND_PUBLIC_ORIGIN", "")
    if len(secret) < 32 or not public_origin.startswith("https://"):
        raise HTTPException(503, "Origin security is not configured")
    supplied = request.headers.get("x-playground-origin-key", "")
    if not hmac.compare_digest(supplied, secret):
        raise HTTPException(403, "Trusted origin required")
    email = request.headers.get("x-playground-verified-email", "").strip().lower()
    if not email or len(email) > 254 or "@" not in email or any(c.isspace() for c in email):
        raise HTTPException(403, "Verified identity required")
    if request.method not in SAFE_METHODS:
        origin = request.headers.get("origin", "")
        if origin.rstrip("/") != public_origin.rstrip("/"):
            raise HTTPException(403, "Origin validation failed")
        if urlsplit(origin).scheme != "https":
            raise HTTPException(403, "Secure origin required")
    return email
