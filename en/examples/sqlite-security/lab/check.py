"""Check only the local teaching service. Exit 0 on success, 1 on mismatch."""
import argparse
import json
from urllib.request import urlopen
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode

def get(path, port):
    try:
        with urlopen(f'http://127.0.0.1:{port}' + path, timeout=3) as r:
            return r.status, json.load(r)
    except HTTPError as r:
        return r.code, json.load(r)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--stage', choices=('baseline', 'blue', 'joint'))
    p.add_argument('--path', choices=('/health', '/metadata', '/diagnostics'))
    p.add_argument('--port', type=int, default=8765)
    args = p.parse_args()
    if bool(args.stage) == bool(args.path):
        p.error('Choose exactly one of --stage or --path.')
    try:
        if args.path:
            status, body = get(args.path, args.port)
            print('HTTP', status, json.dumps(body, ensure_ascii=False))
            return 0 if status == 200 else 1
        expected = {'baseline': (200, 200), 'blue': (404, 200), 'joint': (404, 404)}[args.stage]
        tests = [('/health', 200, {'status': 'ready'}, 'health'),
                 ('/items?' + urlencode({'name': 'Training notebook'}), 200, {'items': [[1, 'Training notebook']]}, 'items: valid name'),
                 ('/items?' + urlencode({'name': "O'Reilly"}), 200, {'items': []}, 'items: apostrophe'),
                 ('/metadata', expected[0], None, 'metadata'),
                 ('/diagnostics', expected[1], None, 'diagnostics')]
        failures = 0
        for path, want_status, want_body, label in tests:
            status, body = get(path, args.port)
            good = status == want_status and (want_body is None or body == want_body)
            if label == 'metadata' and status == 200:
                good = good and isinstance(body.get('database_path'), str)
            if label == 'diagnostics' and status == 200:
                good = good and 'sqlite_version' in body and body.get('database') == 'training.sqlite'
            if status == 404:
                good = good and body == {'error': 'not found'}
            failures += not good
            print(f'{label}: HTTP {status} -> {"PASS" if good else "FAIL"}')
        print(f'{len(tests)-failures}/{len(tests)} checks passed')
        return int(bool(failures))
    except (OSError, URLError, ValueError) as exc:
        print('BLOCKED:', exc)
        return 1

if __name__ == '__main__':
    raise SystemExit(main())
