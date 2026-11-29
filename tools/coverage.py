#!/usr/bin/env python3
"""Measure how complete Pixel2000 is against Breeze, KDE's reference theme.

Pixel2000 is complete when every icon name Breeze ships (in every context,
symbolic names included) and every visible installed app's icon resolves to
a Pixel2000 file or alias link. Exits 1 while anything is missing.

    python3 tools/coverage.py              # table per context
    python3 tools/coverage.py --missing places   # list names still missing
"""
import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEME = ROOT / 'Pixel2000'
BREEZE = Path('/usr/share/icons/breeze')
VALID = re.compile(r'^[a-z0-9._+-]+$')  # skips Breeze's own broken file names


def game_names():
    """App icon names grouped as games in tools/app-groups.tsv (out of scope)."""
    sys.path.insert(0, str(ROOT / 'tools'))
    import groups
    return {n for n, g in groups.app_groups().items() if g == 'Games'}


def breeze_names():
    games = game_names()
    ctx = {}
    for d in sorted(BREEZE.iterdir()):
        if not d.is_dir():
            continue
        for sub in d.iterdir():
            for f in sub.glob('*.svg'):
                n = f.stem
                if d.name == 'apps' and n in games:
                    continue
                if VALID.match(n) and '.sv' not in n:
                    ctx.setdefault(d.name, {})[n] = os.path.realpath(f)
    return ctx


def installed_app_keys():
    """Icon keys of visible installed apps, minus the owner's PERSONAL list."""
    import importlib.util  # the script name has dashes, so load it by path
    spec = importlib.util.spec_from_file_location('lma', ROOT / 'tools/list-missing-apps.py')
    lma = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lma)
    keys = set()
    for app in lma.Gio.AppInfo.get_all():
        if not isinstance(app, lma.Gio.DesktopAppInfo) or not app.should_show():
            continue
        key = lma.original_key(app)
        if not key:
            continue
        app_id = (app.get_id() or '').removesuffix('.desktop')
        if lma.PERSONAL & {key, Path(key).stem, app_id}:
            continue
        if lma.is_game(app) or lma.is_browser_webapp(key):  # out of scope
            continue
        key = Path(key).stem if key.startswith('/') else key
        # JetBrains Toolbox adds a per-install UUID; the drawing uses the base key.
        key = re.sub(r'-[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$', '', key)
        keys.add(lma.LAUNCHER_KEYS.get(key, key))
    return keys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--missing', metavar='CONTEXT', help="list missing names in a context ('apps-installed' for apps)")
    ap.add_argument('--no-apps', action='store_true', help='skip the installed-apps check')
    args = ap.parse_args()

    have = {p.stem for p in THEME.rglob('*.svg')}
    rows, missing = [], {}
    for c, names in breeze_names().items():
        miss = sorted(n for n in names if n not in have)
        missing[c] = miss
        rows.append((c, len(names), len(names) - len(miss), len(miss),
                     len({names[n] for n in miss if not n.endswith('-symbolic')}),
                     sum(n.endswith('-symbolic') for n in miss)))
    if not args.no_apps:
        apps = installed_app_keys()
        miss = sorted(k for k in apps if k not in have)
        missing['apps-installed'] = miss
        rows.append(('apps-installed', len(apps), len(apps) - len(miss), len(miss), len(miss), 0))

    if args.missing:
        print('\n'.join(missing.get(args.missing, [])))
        return 0

    print(f"{'context':16}{'names':>7}{'covered':>9}{'missing':>9}{'drawings':>10}{'symbolic':>10}   done")
    T = [0, 0, 0, 0, 0]
    for c, n, ok, m, d, s in rows:
        pct = 100 * ok / n if n else 100
        bar = '#' * round(pct / 5)
        print(f'{c:16}{n:7}{ok:9}{m:9}{d:10}{s:10}   {pct:5.1f}% {bar}')
        for i, v in enumerate((n, ok, m, d, s)):
            T[i] += v
    print(f"{'TOTAL':16}{T[0]:7}{T[1]:9}{T[2]:9}{T[3]:10}{T[4]:10}   {100 * T[1] / T[0]:5.1f}%")
    print('\n"drawings" = distinct non-symbolic pictures still needed; other missing '
          'names are aliases (relative symlinks to a drawing).')
    return 1 if T[2] else 0


if __name__ == '__main__':
    sys.exit(main())
