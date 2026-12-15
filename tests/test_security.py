import os
from unittest import TestCase
from unittest.mock import patch

from fastapi.testclient import TestClient
from app.main import app
from app.storage import validate_filename

KEY = "A" * 40
ORIGIN = "https://dev-rag-playground.agentictools.uk"

class SecurityTests(TestCase):
    def setUp(self):
        self.settings = patch.dict(os.environ, {
            "PLAYGROUND_ORIGIN_KEY": KEY,
            "PLAYGROUND_PUBLIC_ORIGIN": ORIGIN,
        })
        self.settings.start()
        self.client = TestClient(app)

    def tearDown(self):
        self.settings.stop()

    def test_missing_boundary_denied_on_page_and_api(self):
        for path in ("/", "/api/corpora", "/health", "/assets/app.js"):
            self.assertEqual(self.client.get(path).status_code, 403)

    def test_forged_email_without_shared_key_denied(self):
        r = self.client.get("/api/me", headers={"X-Playground-Verified-Email": "user@example.com"})
        self.assertEqual(r.status_code, 403)

    def test_authenticated_identity(self):
        r = self.client.get("/api/me", headers={
            "X-Playground-Origin-Key": KEY,
            "X-Playground-Verified-Email": "USER@example.com"
        })
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json(), {"email": "user@example.com"})

    def test_csrf_without_matching_origin_denied(self):
        r = self.client.post("/api/corpora", headers={
            "X-Playground-Origin-Key": KEY,
            "X-Playground-Verified-Email": "user@example.com",
            "Origin": "https://attacker.example",
        })
        self.assertEqual(r.status_code, 403)

    def test_filename_traversal_rejected(self):
        for filename in ("../escape.txt", "/tmp/escape.txt", "a\\b.txt", "bad.pdf", ".."):
            with self.subTest(filename=filename):
                with self.assertRaises(Exception):
                    validate_filename(filename)

    def test_no_identity_if_configuration_missing(self):
        with patch.dict(os.environ, {"PLAYGROUND_ORIGIN_KEY": ""}):
            r = self.client.get("/api/me", headers={
                "X-Playground-Origin-Key": KEY,
                "X-Playground-Verified-Email": "user@example.com",
            })
            self.assertEqual(r.status_code, 503)
