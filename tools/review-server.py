#!/usr/bin/env python3
"""Serve the site live from the repo, plus the review test bench API
(development only).

Pages come from site/ and icons from Pixel2000/ as they are on disk, and
icons.json is rebuilt whenever a theme folder changes. A newly drawn icon
shows up on the next reload, with no build step.

The site shows its review controls only when GET api/review answers, so the
public GitHub Pages build (static files, no API) never shows them.

    python3 tools/review-server.py --port 8765      # or: docker compose up -d
    python3 tools/review-server.py --site _site     # serve a finished build instead

Marks are kept in review/marks.json (git-ignored):
    {"apps/firefox": {"name": "firefox", "folder": "apps", "note": "...", "marked": "2026-11-28T15:00:00"}}
"""
import argparse
import importlib.util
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
MANIFEST_LOCK = threading.Lock()


def load_builder():
    spec = importlib.util.spec_from_file_location('build_site', ROOT / 'tools/build-site.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class LiveManifest:
    """icons.json built on demand, cached until the theme changes on disk."""

    def __init__(self):
        self.key, self.body = None, b''

    @staticmethod
    def signature():
        # Adding, removing or renaming a file changes its folder's mtime;
        # editing one changes its own. Group lists live in tools/.
        stamps = [(str(p), p.stat().st_mtime_ns) for p in (ROOT / 'Pixel2000').rglob('*')
                  if p.is_dir() or p.suffix == '.svg']
        stamps += [(str(p), p.stat().st_mtime_ns) for p in (ROOT / 'tools').glob('*.*')
                   if p.suffix in ('.py', '.tsv')]
        # Commits and staging change the dates, not the files.
        stamps += [(str(p), p.stat().st_mtime_ns) for p in (ROOT / '.git/index', ROOT / '.git/HEAD')
                   if p.exists()]
        return hash(tuple(stamps))

    @staticmethod
    def site_signature():
        return hash(tuple((str(p), p.stat().st_mtime_ns) for p in sorted((ROOT / 'site').rglob('*'))))

    def get(self):
        with MANIFEST_LOCK:
            key = self.signature()
            if key != self.key:
                manifest = load_builder().build_manifest()  # reload: picks up script edits too
                self.body = json.dumps(manifest, separators=(',', ':')).encode()
                self.key = key
            return self.body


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
    live = None  # LiveManifest when serving straight from the repo

    def translate_path(self, path):
        # Live mode: pages from site/, the theme from the repo's Pixel2000/.
        if self.live and path.split('?')[0].startswith('/Pixel2000/'):
            rel = super().translate_path(path)[len(self.directory):].lstrip('/')
            return str(ROOT / rel)
        return super().translate_path(path)

    def end_headers(self):
        if self.live:
            # Icon URLs carry ?v=<saved time>, so a redrawn icon gets a new
            # URL: those can be cached for good, which keeps the explorer fast.
            # Everything else is checked again on each load.
            path, _, query = self.path.partition('?')
            versioned = path.startswith('/Pixel2000/') and query.startswith('v=')
            self.send_header('Cache-Control', 'public, max-age=31536000, immutable' if versioned else 'no-cache')
        super().end_headers()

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
        # Live reload: the page polls this and redraws when a drawing changes,
        # or reloads itself when the site's own code changes.
        if self.live and self.path.split('?')[0] == '/api/version':
            return self.end_json(200, {'icons': str(LiveManifest.signature()),
                                       'site': str(LiveManifest.site_signature())})
        if self.live and self.path.split('?')[0] == '/icons.json':
            data = self.live.get()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return None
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
    ap.add_argument('--port', type=int, default=8765)
    ap.add_argument('--site', help='serve this finished build (e.g. _site) instead of the live repo')
    ap.add_argument('--marks', default=str(ROOT / 'review/marks.json'))
    a = ap.parse_args()
    Handler.marks_path = Path(a.marks)
    if a.site:
        site = a.site
    else:
        site = str(ROOT / 'site')
        Handler.live = LiveManifest()
    server = ThreadingHTTPServer(('0.0.0.0', a.port), partial(Handler, directory=site))
    mode = '' if a.site else ' (live: new icons show on reload)'
    print(f'Serving {site}{mode} with review marks in {a.marks} on port {a.port}')
    server.serve_forever()


if __name__ == '__main__':
    main()
