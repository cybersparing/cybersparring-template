"""Local-only CyberSparring training lab; synthetic records only."""
import argparse
import json
import sqlite3
import tempfile
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, parse_qs

def initialize(folder):
    db = folder / "training.sqlite"
    with sqlite3.connect(db) as con:
        con.execute("CREATE TABLE IF NOT EXISTS items (id INTEGER PRIMARY KEY, name TEXT)")
        con.executemany("INSERT OR REPLACE INTO items VALUES (?, ?)", [(1, "Training notebook"), (2, "Training pencil")])
    return db

def server(folder, phase, port=8765):
    db = initialize(folder)
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            url = urlsplit(self.path)
            status, data = 200, {}
            if url.path == "/health":
                data = {"status": "ready"}
            elif url.path == "/items":
                name = parse_qs(url.query).get("name", [""])[0]
                with sqlite3.connect(db) as con:
                    rows = con.execute("SELECT id, name FROM items WHERE name = ?", (name,)).fetchall()
                data = {"items": rows}
            elif url.path == "/diagnostics":
                if phase == "joint":
                    status, data = 404, {"error": "not found"}
                else:
                    data = {"sqlite_version": sqlite3.sqlite_version, "database": db.name}
            elif url.path == "/metadata":
                if phase == "baseline":
                    data = {"database": str(db)}
                else:
                    status, data = 404, {"error": "not found"}
            else:
                status, data = 404, {"error": "not found"}
            payload = json.dumps(data).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
        def log_message(self, *_):
            pass
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--phase", choices=("baseline", "blue", "joint"), default="baseline")
    p.add_argument("--port", type=int, default=8765)
    a = p.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        with server(Path(tmp), a.phase, a.port) as httpd:
            print(f"http://127.0.0.1:{a.port}/health", flush=True)
            httpd.serve_forever()
