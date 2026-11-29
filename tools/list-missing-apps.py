#!/usr/bin/env python3
"""List every installed app that has no Pixel2000 icon yet.

Reads all visible desktop entries (system, Flatpak, Snap, local), finds each
app's original icon file, samples its main colors, and writes:

    docs/APPS-TODO.md    one section per app, ready to hand to an artist
    docs/apps-todo.csv   the same as a table

    python3 tools/list-missing-apps.py
"""
import csv
import gzip
import json
from collections import Counter
import os
from pathlib import Path
import re

import gi
gi.require_version('GdkPixbuf', '2.0')
from gi.repository import Gio, GdkPixbuf, GLib  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
APPS = ROOT / 'Pixel2000/scalable/apps'
HOME = Path.home()
ICON_ROOTS = [
    HOME / '.local/share/icons/hicolor', HOME / '.local/share/flatpak/exports/share/icons/hicolor',
    Path('/var/lib/flatpak/exports/share/icons/hicolor'), Path('/var/lib/snapd/desktop/icons'),
    Path('/usr/local/share/icons/hicolor'), Path('/usr/share/icons/hicolor'),
    Path('/usr/share/pixmaps'), Path('/usr/share/icons/breeze'),
]
OLD_BUILD = HOME / 'kde-setup/icons/app-icon-build.json'
OLD_RECORD = json.loads(OLD_BUILD.read_text()) if OLD_BUILD.is_file() else {}
SKIP_THEMES = {'Pixel2000', 'Win2kSVG-Custom', 'Win2kSVG-Retro-Library'}

CATEGORY_ORDER = [
    ('System', 'KDE & system tools'), ('Settings', 'KDE & system tools'),
    ('Network', 'Internet & communication'), ('WebBrowser', 'Internet & communication'),
    ('Office', 'Office & documents'), ('Development', 'Development'),
    ('Graphics', 'Graphics & photo'), ('AudioVideo', 'Audio & video'),
    ('Audio', 'Audio & video'), ('Video', 'Audio & video'), ('Game', 'Games'),
    ('Utility', 'Utilities'), ('Education', 'Utilities'), ('Science', 'Utilities'),
    ('ChromeWebApp', 'Chrome web apps'),
]
GROUPS = ['KDE & system tools', 'Internet & communication', 'Office & documents',
          'Development', 'Graphics & photo', 'Audio & video', 'Games', 'Utilities',
          'Chrome web apps', 'Other']

# These app drawings use dedicated keys to leave shared KDE glyph names free.
LAUNCHER_KEYS = {
    'apport': 'crash-report',
    'emblem-system-symbolic': 'driver-manager',
    'input-keyboard': 'keyboard-input-method',
    'internet-web-browser-symbolic': 'web-links',
    'system-software-update': 'software-updater',
}

# Launchers that exist only on the owner's machine: personal scripts, local
# builds and web apps pointed at self-hosted servers. Nobody else will have
# these keys, so the public theme doesn't draw them. Match by icon key or by
# desktop file id.
PERSONAL = {
    'opencode-131', 'opencode-164', 'opencode-164-7890',     # local OpenCode builds
    'win2k-comfyui', 'win2k-comfy-control',                   # ComfyUI start scripts
    'chrome-gkepdopffndkpbdkkffcmokinmihjand-Default',        # Jellyfin (own server)
    'chrome-bhcgklblgekkjamahiafknkehcadchfd-Default',        # qBittorrent web UI
    'chrome-nbcfbiolmcfcebhgiedjokhhocpkoepc-Default',        # Friends List
}


# Widely used apps that may not be installed on the machine running this.
# (name, icon key, what to keep from the real logo)
COMMON = [
    ('Elisa', 'elisa', 'KDE music player: orange-to-pink note on a round tile'),
    ('KCalc', 'accessories-calculator', 'calculator: grey body, small display, button grid'),
    ('Haruna', 'haruna', 'KDE video player: purple-blue play triangle'),
    ('Kdenlive', 'kdenlive', 'KDE video editor: dark tile with a film-strip and play mark'),
    ('KMail', 'kmail', 'KDE mail: envelope with a blue accent'),
    ('Kontact', 'kontact', 'KDE personal info suite: envelope and calendar together'),
    ('Merkuro Calendar', 'org.kde.merkuro.calendar', 'KDE calendar: calendar page with a colored header'),
    ('LibreOffice Base', 'libreoffice-base', 'database document: purple page with a database cylinder'),
    ('Chromium', 'chromium', 'Chrome-style ring in blue shades'),
    ('Brave', 'brave-browser', 'orange lion head shield'),
    ('Microsoft Edge', 'microsoft-edge', 'blue-green swirl wave'),
    ('Spotify', 'spotify-client', 'green circle with three curved black bars'),
    ('Signal', 'signal-desktop', 'blue speech bubble with a dashed ring'),
    ('Slack', 'slack', 'four-color hash of rounded bars (blue, green, yellow, pink)'),
    ('Zoom', 'Zoom', 'white video camera on a blue rounded square'),
    ('GIMP', 'gimp', 'Wilber: brown-grey animal holding a paintbrush'),
    ('Inkscape', 'org.inkscape.Inkscape', 'black-and-white mountain with paint drips'),
    ('Audacity', 'audacity', 'orange-red waveform inside blue headphones'),
    ('Blender', 'blender', 'orange ring with a blue eye in the center'),
    ('KeePassXC', 'keepassxc', 'green padlock with a key slot'),
    ('Bitwarden', 'bitwarden', 'white shield on a blue square'),
    ('Nextcloud', 'Nextcloud', 'three white linked circles on blue'),
    ('Transmission', 'transmission', 'red-and-grey radio-tower torrent mark'),
    ('Lutris', 'lutris', 'orange otter head'),
    ('Heroic Games Launcher', 'com.heroicgameslauncher.hgl', 'blue-purple hexagon shield'),
    ('Android Studio', 'android-studio', 'green Android head with a compass'),
]
# Names many apps fall back to when they have no icon of their own.
FALLBACKS = [
    ('Generic program', 'application-x-executable'), ('Web browser', 'internet-web-browser'),
    ('Text editor', 'accessories-text-editor'), ('Mail client', 'internet-mail'),
    ('Image viewer', 'image-viewer'), ('Media player', 'applications-multimedia'),
    ('Games menu', 'applications-games'), ('Office menu', 'applications-office'),
    ('Development menu', 'applications-development'), ('Utilities menu', 'applications-utilities'),
    ('Internet menu', 'applications-internet'), ('Graphics menu', 'applications-graphics'),
    ('System menu', 'applications-system'), ('Settings menu', 'preferences-desktop'),
    ('Plasma app launcher', 'start-here-kde'),
]


def source_of(path):
    p = str(path)
    if '/flatpak/' in p:
        return 'Flatpak'
    if '/snapd/' in p:
        return 'Snap'
    if p.startswith(str(HOME)):
        return 'Local' + (' web app' if 'chrome-' in Path(p).name or 'msedge-' in p else '')
    return 'System package'


def find_icon(key):
    if key.startswith('/'):
        return Path(key) if Path(key).is_file() else None
    best = None
    for root in ICON_ROOTS:
        if not root.is_dir() or root.name in SKIP_THEMES:
            continue
        for ext in ('svg', 'svgz', 'png', 'xpm'):
            hits = [p for p in root.rglob(f'{key}.{ext}') if not SKIP_THEMES & set(p.parts)]
            if not hits:
                continue
            if ext.startswith('svg'):
                return hits[0]
            size = lambda p: max([int(n) for n in re.findall(r'(\d+)x\d+', str(p))] or [0])
            cand = max(hits, key=size)
            if best is None or size(cand) > size(best):
                best = cand
    return best


def colors(path, n=4):
    try:
        if str(path).endswith('.svgz'):
            loader = GdkPixbuf.PixbufLoader()
            loader.set_size(48, 48)
            loader.write(gzip.decompress(Path(path).read_bytes()))
            loader.close()
            pb = loader.get_pixbuf()
        else:
            pb = GdkPixbuf.Pixbuf.new_from_file_at_size(str(path), 48, 48)
    except (GLib.Error, OSError):
        return []
    if not pb.get_has_alpha():
        pb = pb.add_alpha(False, 0, 0, 0)
    data, stride = pb.get_pixels(), pb.get_rowstride()
    count = Counter()
    for y in range(pb.get_height()):
        for x in range(pb.get_width()):
            r, g, b, a = data[y * stride + x * 4: y * stride + x * 4 + 4]
            if a < 200:
                continue
            count[(r // 32 * 32 + 16, g // 32 * 32 + 16, b // 32 * 32 + 16)] += 1
    total = sum(count.values()) or 1
    return [(f'#{r:02x}{g:02x}{b:02x}', round(100 * c / total))
            for (r, g, b), c in count.most_common(n) if c / total >= .04]


def original_key(app):
    """The app's own Icon= value. Older Win2kSVG menu tooling rewrote some
    local .desktop copies to custom keys and recorded the original file in
    X-Win2k-Menu-Source; read the icon from there."""
    key = app.get_string('Icon') or ''
    source = app.get_string('X-Win2k-Menu-Source')
    if source and Path(source).is_file():
        orig = Gio.DesktopAppInfo.new_from_filename(source)
        if orig and orig.get_string('Icon'):
            return orig.get_string('Icon')
    if key.startswith('win2k-'):
        # Last resort: the old builder's record of each app's original icon.
        record = OLD_RECORD.get(Path(app.get_filename()).name, {})
        if record.get('original_icon'):
            return record['original_icon']
    return key


def group_of(cats):
    for c, g in CATEGORY_ORDER:
        if c in cats:
            return g
    return 'Other'


def is_game(app):
    """Games are out of scope: the theme draws no icons for them."""
    cats = set((app.get_categories() or '').split(';'))
    return 'Game' in cats and 'Education' not in cats


BROWSER_WEBAPP = re.compile(r'(chrome|msedge|brave|chromium)-[a-p]{32}-.*')


def is_browser_webapp(key):
    """Chrome/Edge web apps and extensions (chrome-<32 letters>-Default) are out
    of scope: their icons come from the site, and they differ per install."""
    return bool(BROWSER_WEBAPP.fullmatch(Path(key or '').stem))


def main():
    have = {p.stem for p in APPS.glob('*.svg')}
    rows = {}
    overrides = []
    for app in Gio.AppInfo.get_all():
        if not isinstance(app, Gio.DesktopAppInfo) or not app.should_show():
            continue
        key = original_key(app)
        app_id = app.get_id() or ''
        if PERSONAL & {key, Path(key or '').stem, app_id, app_id.removesuffix('.desktop')}:
            continue
        if is_game(app) or is_browser_webapp(key):
            continue
        if not key or Path(key).stem in have or key in have:
            continue
        name = app.get_name()
        note = ''
        if key.startswith('/'):
            stem = Path(key).stem
            if stem.lower() in {'icon', 'logo', 'app'}:
                stem = Path(app.get_filename()).stem.lower()
            note = ('The app points at an image file instead of an icon name, so its '
                    f'`.desktop` file also needs `Icon={stem}`.')
            icon_file = Path(key) if Path(key).is_file() else None
            key = stem
        else:
            icon_file = None
        uuid = re.search(r'-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$', key)
        if uuid:
            note = (f'JetBrains Toolbox names this icon `{key}`, which changes per install. '
                    f'Draw it as `{key[:uuid.start()]}` and point the `.desktop` file there.')
            icon_file = find_icon(key)
            key = key[:uuid.start()]
        if key in LAUNCHER_KEYS:
            icon_file = icon_file or find_icon(key)
            key = LAUNCHER_KEYS[key]
            desktop = app.get_filename()
            if app.get_string('Icon') != key:
                overrides.append((name, desktop, key))
            note = f'The shared icon name belongs to a KDE glyph. Use `Icon={key}` in the launcher.'
        if key in have:
            continue
        if key in rows:
            rows[key]['also'].append(name)
            continue
        icon = icon_file or find_icon(key)
        cats = (app.get_categories() or '').split(';')
        if key.startswith('chrome-'):
            cats = ['ChromeWebApp']
        rows[key] = {
            'name': name, 'key': key,
            'note': note, 'desc': app.get_description() or app.get_string('GenericName') or '',
            'group': group_of(cats), 'source': source_of(app.get_filename()),
            'desktop': app.get_filename(), 'icon': str(icon) if icon else '',
            'colors': colors(icon) if icon else [], 'also': [],
        }

    items = sorted(rows.values(), key=lambda r: (GROUPS.index(r['group']), r['name'].lower()))
    docs = ROOT / 'docs'
    with open(docs / 'apps-todo.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['group', 'app', 'icon_key', 'save_as', 'description', 'source',
                    'main_colors', 'original_icon', 'desktop_file', 'also_used_by'])
        for r in items:
            w.writerow([r['group'], r['name'], r['key'], f"Pixel2000/scalable/apps/{r['key']}.svg",
                        r['desc'], r['source'], ' '.join(c for c, _ in r['colors']),
                        r['icon'], r['desktop'], '; '.join(r['also'])])

    out = ['# App icons still to draw', '',
           f'{len(items)} apps installed on this PC have no Pixel2000 icon yet. '
           'Generated by `tools/list-missing-apps.py`; re-run it after adding icons.', '',
           '## Brief for every icon', '',
           '- Draw on a **32 × 32 pixel grid**. Save as SVG with `width="256" height="256" '
           'viewBox="0 0 32 32" shape-rendering="crispEdges"`. One viewBox unit is one pixel.',
           '- Use filled paths made of whole pixels only: no curves, blur, gradients, strokes, '
           'embedded images or fractional coordinates.',
           '- Artwork about 27 px on its longest side, centered, roughly 2 px of margin. '
           'A 1-pixel dark outline around the silhouette.',
           '- Keep what makes the app recognizable: its subject, silhouette and main colors '
           '(listed below, sampled from the real icon). Simplify everything else. '
           '4–10 flat colors, with shading in blocks of at least 2 pixels.',
           '- Classic Windows 2000 feel: chunky, slightly 3D, stepped highlights on the top-left '
           'and shadow on the bottom-right.',
           '- Draw any letters yourself on the grid; never shrink lettering from the logo. '
           'Check it reads at 24 and 32 px.',
           '- Save the file under the **icon key** shown, exactly, in `Pixel2000/scalable/apps/`.',
           '- Don\'t copy or trace another icon theme. Look at the real logo, then draw your own.',
           '']
    for g in GROUPS:
        group = [r for r in items if r['group'] == g]
        if not group:
            continue
        out += [f'## {g} ({len(group)})', '']
        for r in group:
            out.append(f"### {r['name']}")
            out.append('')
            if r['desc']:
                out.append(f"- **What it is:** {r['desc']}")
            out.append(f"- **Icon key:** `{r['key']}` → save as `Pixel2000/scalable/apps/{r['key']}.svg`")
            if r['colors']:
                out.append('- **Main colors in the real icon:** ' +
                           ', '.join(f'`{c}` ({p}%)' for c, p in r['colors']))
            if r['icon']:
                out.append(f"- **Original icon to look at:** `{r['icon']}`")
            else:
                out.append('- **Original icon:** not found on disk; look up the official logo')
            if r['note']:
                out.append(f"- **Note:** {r['note']}")
            if r['also']:
                out.append('- **Same icon also used by:** ' + ', '.join(r['also']))
            out.append(f"- **Installed as:** {r['source']}")
            out.append('')
    common = [c for c in COMMON if c[1] not in rows and c[1] not in have]
    if common:
        out += [f'## Popular apps not installed here ({len(common)})', '',
                'Not on this PC, so there are no sampled colors. Look up the official logo. '
                'Check the icon key after installing with `grep ^Icon= <app>.desktop`; '
                'Flatpak builds usually use the app ID instead.', '',
                '| App | Icon key | Keep from the real logo |', '|---|---|---|']
        out += [f'| {n} | `{k}` | {d} |' for n, k, d in common]
        out.append('')
    falls = [f for f in FALLBACKS if f[1] not in rows and f[1] not in have]
    if falls:
        out += [f'## Generic fallback icons ({len(falls)})', '',
                'Apps and menu categories without an icon of their own fall back to these '
                'names, so each one fixes many places at once. Draw them as classic '
                'desktop symbols (a globe for the browser, a notepad for the text editor).', '',
                '| Icon | Icon key |', '|---|---|']
        out += [f'| {n} | `{k}` |' for n, k in falls]
        out.append('')
    if overrides:
        out += ['## Needs a launcher override', '',
                'These launchers need a dedicated Pixel2000 icon key. Apply the listed '
                '`Icon=` value in the launcher configuration outside this repo.', '',
                '| App | Desktop file | Icon key |', '|---|---|---|']
        out += [f'| {name} | `{desktop}` | `{key}` |'
                for name, desktop, key in sorted(overrides)]
        out.append('')
    with open(docs / 'apps-todo.csv', 'a', newline='') as f:
        w = csv.writer(f)
        for n, k, d in common:
            w.writerow(['Popular apps not installed here', n, k, f'Pixel2000/scalable/apps/{k}.svg',
                        d, 'Not installed', '', '', '', ''])
        for n, k in falls:
            w.writerow(['Generic fallback icons', n, k, f'Pixel2000/scalable/apps/{k}.svg',
                        '', '', '', '', '', ''])
    out[2] = (f'{len(items)} installed apps, {len(common)} popular apps and {len(falls)} '
              'generic icons still need a Pixel2000 drawing. Generated by '
              '`tools/list-missing-apps.py`; re-run it after adding icons.')
    home = str(HOME)
    (docs / 'APPS-TODO.md').write_text('\n'.join(out).replace(home, '~'))
    csv_path = docs / 'apps-todo.csv'
    csv_path.write_text(csv_path.read_text().replace(home, '~'))
    print(f'{len(items)} apps -> docs/APPS-TODO.md, docs/apps-todo.csv')


if __name__ == '__main__':
    main()
