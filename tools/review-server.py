#!/usr/bin/env python3
"""Serve the built site plus the review test bench API (development only).

The site shows its review controls only when GET api/review answers, so the
public GitHub Pages build (static files, no API) never shows them.

    python3 tools/build-site.py
    python3 tools/review-server.py --port 8420      # or: docker compose up -d

Marks are kept in review/marks.json (git-ignored):
    {"apps/firefox": {"name": "firefox", "folder": "apps", "note": "...", "marked": "2026-11-28T15:00:00"}}
"""
import argparse
import json
import os
import tempfile
import threading
from datetime import datetime
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCK = threading.Lock()


def load(path):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return {}


def save(path, marks):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, suffix='.tmp')
    with os.fdopen(fd, 'w') as f:
        json.dump(marks, f, indent=1, sort_keys=True, ensure_ascii=False)
        f.write('\n')
    os.replace(tmp, path)


class Handler(SimpleHTTPRequestHandler):
    marks_path = None

    def end_json(self, code, body):
        data = json.dumps(body, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path.split('?')[0] == '/api/review':
            with LOCK:
                return self.end_json(200, load(self.marks_path))
        return super().do_GET()

    def do_POST(self):
        """Body: {"folder": "apps", "name": "firefox", "redo": true, "note": "..."}"""
        if self.path.split('?')[0] != '/api/review':
            return self.end_json(404, {'error': 'not found'})
        try:
            n = int(self.headers.get('Content-Length', 0))
            body = json.loads(self.rfile.read(min(n, 65536)) or b'{}')
            folder, name = str(body['folder']), str(body['name'])
        except (ValueError, KeyError, TypeError):
            return self.end_json(400, {'error': 'expected folder, name, redo'})
        if '/' in folder or '/' in name or '..' in folder + name:
            return self.end_json(400, {'error': 'bad name'})
        key = f'{folder}/{name}'
        with LOCK:
            marks = load(self.marks_path)
            if body.get('redo'):
                old = marks.get(key, {})
                marks[key] = {
                    'folder': folder, 'name': name,
                    'note': str(body.get('note', old.get('note', '')))[:2000],
                    'marked': old.get('marked') or datetime.now().isoformat(timespec='seconds'),
                }
            else:
                marks.pop(key, None)
            save(self.marks_path, marks)
            return self.end_json(200, marks)

    def log_message(self, fmt, *args):
        if self.command == 'POST':
            super().log_message(fmt, *args)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--port', type=int, default=8420)
    ap.add_argument('--site', default=str(ROOT / '_site'))
    ap.add_argument('--marks', default=str(ROOT / 'review/marks.json'))
    a = ap.parse_args()
    Handler.marks_path = Path(a.marks)
    server = ThreadingHTTPServer(('0.0.0.0', a.port), partial(Handler, directory=a.site))
    print(f'Serving {a.site} with review marks in {a.marks} on port {a.port}')
    server.serve_forever()


if __name__ == '__main__':
    main()
