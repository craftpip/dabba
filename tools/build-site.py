#!/usr/bin/env python3
"""Build the showcase site into _site/: the static pages, a dereferenced copy
of the theme, and icons.json listing every icon.

    python3 tools/build-site.py            # then open _site/index.html
    python3 -m http.server -d _site 8000   # or serve it
"""
import json
import re
from pathlib import Path
import shutil
import subprocess
import sys
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
import groups  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
THEME = ROOT / 'Pixel2000'
OUT = ROOT / '_site'
CATEGORIES = {  # folder -> (id, label), in display order
    'places': ('folders', 'Folders'),
    'mimetypes': ('files', 'File types'),
    'apps': ('apps', 'Apps'),
    'devices': ('drives', 'Drives'),
    'actions': ('toolbar', 'Toolbar'),
    'emblems': ('emblems', 'Emblems'),
    'preferences': ('settings', 'Settings'),
    'status': ('tray', 'Tray'),
    'applets': ('widgets', 'Widgets'),
    'emotes': ('emoji', 'Emoji'),
    'symbolic': ('symbolic', 'Symbolic'),
    'animations': ('animations', 'Animations'),
}
# Folders that only exist at a fixed size (not under scalable/).
FIXED = {'animations': '22x22'}
# The theme ships 604 tray files (every battery level, signal strength and
# -symbolic/-rtl name). The site shows one of each indicator and key states.
TRAY_MAIN = '''
audio-volume-high audio-volume-medium audio-volume-low audio-volume-muted
microphone-sensitivity-high microphone-sensitivity-muted
network-wireless-100 network-wireless-40 network-wireless-disconnected
network-wired network-vpn network-flightmode-on
preferences-system-bluetooth preferences-system-bluetooth-inactive-symbolic
battery-100 battery-060 battery-020 battery-080-charging battery-caution
brightness-high notifications notifications-disabled device-notifier
klipper-symbolic kdeconnect-tray keyboard-layout input-caps-on printer
weather-clear weather-few-clouds weather-overcast media-playback-playing
plasmavault-symbolic system-software-update camera-on
claude-tray discord-tray discord-tray-connected discord-tray-speaking
discord-tray-muted discord-tray-deafened discord-tray-unread
handy-tray handy-tray-recording handy-tray-transcribing handy-tray-warning
steam_tray_mono telegram-panel telegram-attention-panel telegram-mute-panel
vlc-panel remmina-panel toolbox-tray-color
'''.split()

# App icon -> its panel tray glyphs (white on black). The site shows them
# together in the Properties dialog. Patterns match file stems in status/,
# plus any app-folder tray glyph named <app>.tray.
TRAY_FAMILIES = {
    'claude-desktop': r'claude-tray',
    'com.discordapp.Discord': r'discord-tray(-.*)?',
    'win2k-handy': r'handy-tray(-.*)?',
    'steam': r'steam_tray.*',
    'org.telegram.desktop': r'telegram-.*panel',
    'org.videolan.VLC': r'vlc(-panel)?',
    'org.remmina.Remmina': r'remmina-(panel|status)',
    'jetbrains-toolbox': r'toolbox-tray.*',
    'kdeconnect': r'kdeconnect-tray',
}


def tray_families():
    """Map each app to its tray glyph paths, and each glyph path to its app."""
    import re
    status = sorted(p.stem for p in (THEME / 'scalable/status').glob('*.svg'))
    kids, parent = {}, {}
    apps = {p.stem for p in (THEME / 'scalable/apps').glob('*.svg')}
    for app, pattern in TRAY_FAMILIES.items():
        if app not in apps:
            continue
        found = [f'status/{n}' for n in status if re.fullmatch(pattern, n)]
        found += [f'apps/{n}' for n in sorted(apps) if n == f'{app}.tray']
        if found:
            kids[app] = found
            for f in found:
                parent[f] = app
    for n in sorted(apps):  # e.g. org.kde.neochat.tray -> org.kde.neochat
        if n.endswith('.tray') and n[:-5] in apps and n[:-5] not in kids:
            kids[n[:-5]] = [f'apps/{n}']
            parent[f'apps/{n}'] = n[:-5]
    return kids, parent


def icon_recency():
    """Rank drawings by their latest Git change, with local edits first."""
    def git(*args):
        return subprocess.check_output(
            ['git', *args, '--', 'Pixel2000'], cwd=ROOT, text=True,
            stderr=subprocess.DEVNULL,
        )

    try:
        working = git('diff', '--name-only', '-z', 'HEAD')
        working += git('ls-files', '--others', '--exclude-standard', '-z')
        history = git('log', '--format=%x1e', '--name-only', '-z')
    except (OSError, subprocess.CalledProcessError):
        return {}

    ranks = {}
    for rank, paths in enumerate([working, *history.split('\x1e')]):
        for name in paths.split('\0'):
            path = Path(name.lstrip('\n'))
            folder = path.parent.name
            if path.suffix == '.svg' and folder in CATEGORIES:
                category = CATEGORIES[folder][0]
                ranks.setdefault((category, path.stem), rank)
    return ranks


def icon_dates():
    """(category, name) -> (added, updated) as Unix times from Git history.
    Uncommitted edits and new files use their modified time."""
    import time
    def git(*args):
        return subprocess.check_output(['git', *args, '--', 'Pixel2000'], cwd=ROOT,
                                       text=True, stderr=subprocess.DEVNULL)
    try:
        history = git('log', '--format=%x1e%ct', '--name-only', '-z')
        changed = git('diff', '--name-only', '-z', 'HEAD')
        new = git('ls-files', '--others', '--exclude-standard', '-z')
    except (OSError, subprocess.CalledProcessError):
        return {}

    def key(name):
        path = Path(name.strip('\n'))
        if path.suffix != '.svg' or path.parent.name not in CATEGORIES:
            return None
        return CATEGORIES[path.parent.name][0], path.stem

    added, updated = {}, {}
    for block in history.split('\x1e')[1:]:
        stamp, _, names = block.partition('\n')
        t = int(stamp.strip('\0\n'))
        for name in names.split('\0'):
            k = key(name)
            if k:
                updated.setdefault(k, t)
                added[k] = t  # history runs newest first, so the last one is the oldest
    # Uncommitted edits use the file's own modified time, so icons being
    # redrawn right now still sort among themselves by when each was saved.
    now = int(time.time())

    def mtime(name):
        try:
            return int((ROOT / name.strip('\n')).stat().st_mtime)
        except OSError:
            return now
    for name in changed.split('\0'):
        k = key(name)
        if k:
            updated[k] = max(updated.get(k, 0), mtime(name))
    for name in new.split('\0'):
        k = key(name)
        if k:
            added[k] = updated[k] = mtime(name)
    return {k: (added.get(k, updated[k]), updated[k]) for k in updated}


def theme_coverage():
    """Read the canonical coverage report when the build has Breeze installed."""
    script = ROOT / 'tools/coverage.py'
    if not script.is_file() or not Path('/usr/share/icons/breeze').is_dir():
        return None
    result = subprocess.run([sys.executable, str(script)], cwd=ROOT,
                            capture_output=True, text=True)
    if result.returncode not in (0, 1):
        return None
    contexts = []
    for line in result.stdout.splitlines():
        fields = line.split()
        if len(fields) < 7 or not fields[6].endswith('%'):
            continue
        name, total, covered, *_ = fields
        if not total.isdecimal() or not covered.isdecimal():
            continue
        row = {'context': name, 'total': int(total), 'covered': int(covered)}
        if name == 'TOTAL' and row['total'] > 0:
            return {**row, 'contexts': contexts}
        contexts.append(row)
    return None


def build_manifest():
    """The icons.json data: every drawing found in Pixel2000/ right now, so a
    new icon shows up on the site as soon as its file exists. The dev server
    (tools/review-server.py) calls this live; the Pages build writes it out."""
    icons = []
    app_groups = groups.app_groups()
    for folder, (cat, _) in CATEGORIES.items():
        base = FIXED.get(folder, 'scalable')
        files = sorted((THEME / base / folder).glob('*.svg'))
        # Tray: the key indicators first, then every other drawn state.
        main = [THEME / 'scalable/status' / f'{n}.svg' for n in TRAY_MAIN] if folder == 'status' else []
        files = main + [f for f in files if f not in main]
        # Other names that reuse a drawing (symlinks), so search finds them too.
        aliases = {}
        for link in (THEME / base / folder).glob('*.svg'):
            if link.is_symlink():
                aliases.setdefault(link.resolve().stem, []).append(link.stem)
        for svg in files:
            if svg.is_symlink():
                continue  # same drawing under another name
            entry = {'n': svg.stem, 'c': cat, 'g': groups.group_of(folder, svg.stem, app_groups)}
            if svg.stem in aliases:
                entry['al'] = sorted(aliases[svg.stem])
            if folder == 'apps' and any(
                key.startswith('steam_icon_') for key in [svg.stem, *entry.get('al', [])]
            ):
                title = ElementTree.parse(svg).findtext('{http://www.w3.org/2000/svg}title')
                if title:
                    entry['label'] = title.strip()
            if base != 'scalable':
                entry['f'] = f'{base}/{folder}/{svg.name}'
            # Saved time, so a redrawn icon gets a new URL and the browser
            # fetches it again instead of showing its cached copy.
            entry['v'] = int(svg.stat().st_mtime)
            # One-colour glyph that takes the panel's text colour; the site
            # draws it in the colour of whatever it sits on, as Plasma does.
            svg_text = svg.read_text(errors='ignore')
            if 'current-color-scheme' in svg_text:
                entry['m'] = 1
                if folder == 'actions':
                    roles = {p.get('class') for p in ElementTree.fromstring(svg_text)
                             if p.tag == '{http://www.w3.org/2000/svg}path'}
                    # A semantic one-colour action keeps its red/green accent
                    # in the review mask, just as its Plasma stylesheet does.
                    if roles == {'ColorScheme-NegativeText'}:
                        entry['tone'] = 'negative'
                    elif roles == {'ColorScheme-PositiveText'}:
                        entry['tone'] = 'positive'
            small = [s for s in (16, 22, 24)
                     if (THEME / f'{s}x{s}' / folder / svg.name).exists()]
            if small:
                entry['s'] = small
            icons.append(entry)
    kids, parent = tray_families()
    for entry in icons:
        folder = next(f for f, (c, _) in CATEGORIES.items() if c == entry['c'])
        path = f"{folder}/{entry['n']}"
        if entry['c'] == 'apps' and entry['n'] in kids:
            entry['t'] = kids[entry['n']]
        if path in parent:
            entry['p'] = parent[path]
    dates = icon_dates()
    for entry in icons:
        a_u = dates.get((entry['c'], entry['n']))
        if a_u:
            entry['a'], entry['u'] = a_u
    ranks = icon_recency()
    icons.sort(key=lambda icon: ranks.get((icon['c'], icon['n']), float('inf')))
    total = sum(1 for p in (THEME / 'scalable').rglob('*.svg'))
    manifest = {
        'total': total,
        'categories': [{'id': c, 'label': l, 'folder': f, 'groups': groups.group_order(f)}
                       for f, (c, l) in CATEGORIES.items()],
        'icons': icons,
    }
    coverage = theme_coverage()
    if coverage:
        manifest['coverage'] = coverage
    return manifest


def strip_dev_bench(desktop):
    """Cut the owner's review bench out of the published demo. It is a
    development tool: the public pages carry neither its controls nor its
    styles, and the script then never asks for api/review."""
    cuts = {
        'index.html': [
            r'[ \t]*<!-- Review test bench[^>]*-->\n[ \t]*<div class="toolbar-group review-bar".*?</div>\n',
            r'[ \t]*<div class="p-review" hidden>.*?</div>\n',
        ],
        'style.css': [r'/\* -+ Review test bench.*?(?=/\* -+ )'],
    }
    for name, patterns in cuts.items():
        path = desktop / name
        text = path.read_text()
        for pattern in patterns:
            text, n = re.subn(pattern, '', text, flags=re.S)
            if n != 1:
                raise SystemExit(f'{name}: review bench not found, so it was not stripped ({pattern})')
        path.write_text(text)


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(ROOT / 'site', OUT)
    strip_dev_bench(OUT / 'desktop')
    # Pages can't serve symlinks, so copy real files.
    shutil.copytree(THEME, OUT / 'Pixel2000', symlinks=False)
    manifest = build_manifest()
    (OUT / 'icons.json').write_text(json.dumps(manifest, separators=(',', ':')))
    print(f"{len(manifest['icons'])} icons -> {OUT}")


if __name__ == '__main__':
    main()
