"""Reproducible, non-destructive checks of the local demonstration."""
import json
import tempfile
import threading
import unittest
from pathlib import Path
from urllib.request import urlopen
from urllib.error import HTTPError
from urllib.parse import urlencode
from app import server

class LabTests(unittest.TestCase):
    def test_phases(self):
        for phase, metadata, diagnostics in [("baseline", 200, 200), ("blue", 404, 200), ("joint", 404, 404)]:
            with self.subTest(phase=phase), tempfile.TemporaryDirectory() as tmp:
                with server(Path(tmp), phase, 0) as s:
                    thread = threading.Thread(target=s.serve_forever, daemon=True)
                    thread.start()
                    base = f"http://127.0.0.1:{s.server_port}"
                    def get(path):
                        try:
                            with urlopen(base + path, timeout=3) as r:
                                return r.status, json.load(r)
                        except HTTPError as r:
                            return r.code, json.load(r)
                    try:
                        self.assertEqual(get("/health"), (200, {"status": "ready"}))
                        self.assertEqual(get("/metadata")[0], metadata)
                        self.assertEqual(get("/diagnostics")[0], diagnostics)
                        self.assertEqual(get("/items?" + urlencode({"name": "Training notebook"})), (200, {"items": [[1, "Training notebook"]]}))
                        self.assertEqual(get("/items?" + urlencode({"name": "O'Reilly"})), (200, {"items": []}))
                    finally:
                        s.shutdown()
                        thread.join()

if __name__ == "__main__":
    unittest.main(verbosity=2)
