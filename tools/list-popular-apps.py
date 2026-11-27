#!/usr/bin/env python3
"""Write docs/POPULAR-APPS.md: popular developer, creative and business apps
and whether Pixel2000 has their icon yet. The list lives in popular_apps.py."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from popular_apps import GROUPS  # noqa: E402

have = {p.stem for p in (ROOT / 'Pixel2000').rglob('*.svg')}
lines = ['# Popular apps for developers, creative work and business', '',
         'Apps people commonly install on Linux, whether or not they are on the owner\'s',
         'machine. The first icon key is the one to draw (usually the Flathub app ID,',
         'which is also its icon name); the other keys are names the same app uses in',
         'distro packages or snaps, and become links. Regenerate with',
         '`python3 tools/list-popular-apps.py`; edit the list in `tools/popular_apps.py`.', '']
total = done = 0
for title, apps in GROUPS:
    rows = []
    for name, keys in apps:
        ks = keys.split()
        got = [k for k in ks if k in have]
        state = 'done' if len(got) == len(ks) else ('partial' if got else 'to draw')
        total += 1
        done += state == 'done'
        rows.append(f'| {name} | `{ks[0]}` | {", ".join(f"`{k}`" for k in ks[1:]) or "—"} | {state} |')
    lines += [f'## {title} ({len(apps)})', '', '| App | Icon key | Other keys | Status |', '|---|---|---|---|'] + rows + ['']
lines.insert(8, f'**{done} of {total} apps done.**\n')
(ROOT / 'docs/POPULAR-APPS.md').write_text('\n'.join(lines))
print(f'{done}/{total} done')
