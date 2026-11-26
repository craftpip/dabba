#!/usr/bin/env python3
"""Build the showcase site into _site/: the static pages, a dereferenced copy
of the theme, and icons.json listing every icon.

    python3 tools/build-site.py            # then open _site/index.html
    python3 -m http.server -d _site 8000   # or serve it
"""
import json
import os
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent.parent
THEME = ROOT / 'Pixel2000'
OUT = ROOT / '_site'
CATEGORIES = {  # folder -> (id, label), in display order
    'places': ('folders', 'Folders'),
    'mimetypes': ('files', 'File types'),
    'apps': ('apps', 'Apps'),
    'devices': ('drives', 'Drives'),
    'actions': ('toolbar', 'Toolbar'),
    'status': ('tray', 'Tray'),
}


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(ROOT / 'site', OUT)
    # Pages can't serve symlinks, so copy real files.
    shutil.copytree(THEME, OUT / 'Pixel2000', symlinks=False)

    icons = []
    for folder, (cat, _) in CATEGORIES.items():
        for svg in sorted((THEME / 'scalable' / folder).glob('*.svg')):
            entry = {'n': svg.stem, 'c': cat}
            if svg.is_symlink():
                entry['a'] = Path(os.readlink(svg)).stem
            small = [s for s in (16, 24)
                     if (THEME / f'{s}x{s}' / folder / svg.name).exists()]
            if small:
                entry['s'] = small
            icons.append(entry)
    manifest = {
        'categories': [{'id': c, 'label': l, 'folder': f}
                       for f, (c, l) in CATEGORIES.items()],
        'icons': icons,
    }
    (OUT / 'icons.json').write_text(json.dumps(manifest, separators=(',', ':')))
    print(f'{len(icons)} icons -> {OUT}')


if __name__ == '__main__':
    main()
