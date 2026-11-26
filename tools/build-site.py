#!/usr/bin/env python3
"""Build the showcase site into _site/: the static pages, a dereferenced copy
of the theme, and icons.json listing every icon.

    python3 tools/build-site.py            # then open _site/index.html
    python3 -m http.server -d _site 8000   # or serve it
"""
import json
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


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(ROOT / 'site', OUT)
    # Pages can't serve symlinks, so copy real files.
    shutil.copytree(THEME, OUT / 'Pixel2000', symlinks=False)

    icons = []
    for folder, (cat, _) in CATEGORIES.items():
        files = sorted((THEME / 'scalable' / folder).glob('*.svg'))
        if folder == 'status':
            files = [THEME / 'scalable/status' / f'{n}.svg' for n in TRAY_MAIN]
        for svg in files:
            if svg.is_symlink():
                continue  # same drawing under another name
            entry = {'n': svg.stem, 'c': cat}
            small = [s for s in (16, 24)
                     if (THEME / f'{s}x{s}' / folder / svg.name).exists()]
            if small:
                entry['s'] = small
            icons.append(entry)
    total = sum(1 for p in (THEME / 'scalable').rglob('*.svg'))
    manifest = {
        'total': total,
        'categories': [{'id': c, 'label': l, 'folder': f}
                       for f, (c, l) in CATEGORIES.items()],
        'icons': icons,
    }
    (OUT / 'icons.json').write_text(json.dumps(manifest, separators=(',', ':')))
    print(f'{len(icons)} icons -> {OUT}')


if __name__ == '__main__':
    main()
