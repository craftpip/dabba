#!/usr/bin/env python3
"""Build the dabba download packages into dist/.

Every part is its own package, so people can take only what they want. Each
one installs from System Settings with "Install from File…" on its page:

    dabba-icons.tar.gz              Colors & Themes > Icons
    dabba-plasma-style.tar.gz       Colors & Themes > Plasma Style
    dabba-window-decoration.tar.gz  Colors & Themes > Window Decorations
    dabba.colors, dabba-light.colors   Colors & Themes > Colors
    dabba-global-theme.tar.gz       Colors & Themes > Global Theme
    dabba-light-global-theme.tar.gz (the Global Themes need the parts)
    dabba-suite.tar.gz              everything plus install.sh

    python3 tools/build-packages.py             # packages only
    python3 tools/build-packages.py --previews  # also redraw the Global Theme
                                                # previews from the dev site
The previews are taken with headless Chrome from the running dev site
(http://127.0.0.1:8765/desktop/?preview) on a plain desktop, then saved into the
Global Theme folders, where they are committed.
"""
import argparse
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
SITE = 'http://127.0.0.1:8765/desktop/'
LNF = ROOT / 'plasma' / 'look-and-feel'
THEMES = {'org.dabba.desktop': 'dark', 'org.dabba.light.desktop': 'light'}


def tar(name, parts):
    """parts: [(path in repo, name inside the archive)]"""
    out = DIST / name
    with tarfile.open(out, 'w:gz') as t:
        for src, arc in parts:
            t.add(ROOT / src, arcname=arc)
    print(f'  {out.relative_to(ROOT)}  {out.stat().st_size // 1024} KB')


def previews():
    chrome = shutil.which('google-chrome') or shutil.which('chromium') or shutil.which('chromium-browser')
    if not chrome:
        sys.exit('Chrome or Chromium is needed for --previews')
    try:
        from PIL import Image
    except ImportError:
        sys.exit('Pillow is needed for --previews (python3-pil)')
    for ident, scheme in THEMES.items():
        with tempfile.TemporaryDirectory() as tmp:
            shot = Path(tmp) / 'shot.png'
            subprocess.run([chrome, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                            f'--user-data-dir={tmp}/profile', '--window-size=1920,1080',
                            '--virtual-time-budget=8000', f'--screenshot={shot}',
                            f'{SITE}?preview={scheme}'], check=True, capture_output=True)
            im = Image.open(shot).convert('RGB')
            dest = LNF / ident / 'contents' / 'previews'
            dest.mkdir(parents=True, exist_ok=True)
            im.save(dest / 'fullscreenpreview.jpg', quality=90)
            im.resize((600, 337), Image.LANCZOS).save(dest / 'preview.png')
            print(f'  previews for {ident}')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--previews', action='store_true', help='redraw the Global Theme previews first')
    a = ap.parse_args()
    if a.previews:
        previews()
    shutil.rmtree(DIST, ignore_errors=True)
    DIST.mkdir()
    print('Packages:')
    tar('dabba-icons.tar.gz', [('dabba', 'dabba')])
    tar('dabba-plasma-style.tar.gz', [('plasma/desktoptheme/dabba', 'dabba')])
    tar('dabba-window-decoration.tar.gz', [('aurorae/themes/dabba', 'dabba')])
    for f in ('dabba.colors', 'dabba-light.colors'):
        shutil.copy(ROOT / 'color-schemes' / f, DIST / f)
        print(f'  dist/{f}')
    tar('dabba-global-theme.tar.gz', [('plasma/look-and-feel/org.dabba.desktop', 'org.dabba.desktop')])
    tar('dabba-light-global-theme.tar.gz', [('plasma/look-and-feel/org.dabba.light.desktop', 'org.dabba.light.desktop')])
    tar('dabba-suite.tar.gz', [(p, f'dabba/{p}') for p in (
        'dabba', 'plasma', 'aurorae', 'color-schemes', 'install.sh', 'README.md', 'LICENSE')])


if __name__ == '__main__':
    main()
