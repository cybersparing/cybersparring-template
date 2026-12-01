"""Local-only SQLite teaching service. No real data; never bind to a public interface."""
import argparse
import json
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, parse_qs
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def make_server(port):
    db = ROOT / 'training.sqlite'
    if not db.is_file():
        raise SystemExit('Run python init_db.py first.')
    settings = json.loads((ROOT / 'settings.json').read_text(encoding='utf-8'))
    if set(settings) != {'expose_path', 'expose_diagnostics'} or any(type(v) is not bool for v in settings.values()):
        raise SystemExit('Invalid settings.json: both values must be JSON booleans.')
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            url = urlsplit(self.path)
            status, data = 200, {}
            if url.path == '/health':
                data = {'status': 'ready'}
            elif url.path == '/items':
                name = parse_qs(url.query).get('name', [''])[0]
                with sqlite3.connect(db.as_uri() + '?mode=ro', uri=True) as con:
                    rows = con.execute('SELECT id, name FROM items WHERE name = ?', (name,)).fetchall()
                data = {'items': rows}
            elif url.path == '/metadata' and settings['expose_path']:
                data = {'database_path': str(db)}
            elif url.path == '/diagnostics' and settings['expose_diagnostics']:
                data = {'sqlite_version': sqlite3.sqlite_version, 'database': db.name}
            else:
                status, data = 404, {'error': 'not found'}
            payload = json.dumps(data).encode()
            self.send_response(status)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
        def log_message(self, *_):
            pass
    return ThreadingHTTPServer(('127.0.0.1', port), Handler)

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--port', type=int, default=8765)
    args = p.parse_args()
    with make_server(args.port) as httpd:
        print(f'Ready: http://127.0.0.1:{httpd.server_port}/health', flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
