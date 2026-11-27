#!/usr/bin/env python3
"""Inventory Breeze icons missing from Pixel2000's non-app contexts."""

import argparse
from collections import Counter
import os
from pathlib import Path
import re
import shutil
import subprocess
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
THEME = ROOT / "Pixel2000"
CONTEXTS = ("places", "mimetypes", "devices", "actions", "emblems", "categories")
ICON_SUFFIXES = {".svg", ".svgz", ".png", ".xpm"}
BRIEF = """## Brief for every icon

- Look at Breeze's reference for the subject and silhouette. Draw new art by
  hand on the pixel grid and follow [DESIGN.md](DESIGN.md).
- Use a 32 × 32 grid and integer horizontal and vertical edges. Use flat fills
  and a dark outline. Draw lettering separately and check it at 24 and 32 px.
- Keep recognizable folder, file, device, action, emblem and category motifs.
  Use the flat white treatment only for right-side tray indicators.
- Check whether a Breeze alias or a Pixel2000 drawing in another context can
  share the same artwork before drawing a new icon.
"""

# KDE Frameworks KStandardAction registers these icon names for Dolphin's
# standard actions. The mapping is defined in KConfigWidgets' kstandardaction_p.h.
STANDARD_ACTION_ICONS = {
    "back": "go-previous",
    "close": "document-close",
    "configuretoolbars": "configure-toolbars",
    "copy": "edit-copy",
    "cut": "edit-cut",
    "deletefile": "edit-delete",
    "find": "edit-find",
    "forward": "go-next",
    "hamburgermenu": "application-menu",
    "home": "go-home",
    "keybindings": "configure-shortcuts",
    "movetotrash": "trash-empty",
    "paste": "edit-paste",
    "preferences": "configure",
    "quit": "application-exit",
    "redisplay": "view-refresh",
    "redo": "edit-redo",
    "renamefile": "edit-rename",
    "selectall": "edit-select-all",
    "showmenubar": "show-menu",
    "switchapplicationlanguage": "preferences-desktop-locale",
    "undo": "edit-undo",
    "up": "go-up",
    "zoomin": "zoom-in",
    "zoomout": "zoom-out",
}
STANDARD_ACTION = re.compile(r"\bKStandardAction::(?:name\(\s*KStandardAction::)?([A-Za-z]+)")
THEME_ICON = re.compile(
    r'\b(?:QIcon::fromTheme|QIcon::hasThemeIcon|setIconName)\(\s*'
    r'(?:QStringLiteral\(|QLatin1String(?:View)?\()?\s*"([\w.-]+)"'
)
FOLDER_CHOICE = re.compile(r'StringPair\{[^\n]*QStringLiteral\("(folder-[\w.-]+)"\)')
XML_ICON = re.compile(r'\b(?:icon|theme)="([\w.-]+)"')


def desktop_usage():
    locations = [
        os.environ.get("XDG_DATA_HOME", str(Path.home() / ".local/share")),
        *os.environ.get("XDG_DATA_DIRS", "/usr/local/share:/usr/share").split(":"),
    ]
    counts = Counter()
    seen = set()
    for directory in filter(None, locations):
        apps = Path(directory) / "applications"
        for desktop in sorted(apps.rglob("*.desktop")):
            desktop_id = desktop.relative_to(apps).as_posix().replace("/", "-")
            if desktop_id in seen or not desktop.is_file():
                continue
            seen.add(desktop_id)
            for line in desktop.read_text(errors="replace").splitlines():
                if line.startswith("Icon="):
                    key = line.removeprefix("Icon=").strip()
                    if key and not Path(key).is_absolute():
                        counts[key] += 1
    return counts


def mime_usage():
    counts = Counter()
    for path in sorted(Path("/usr/share/mime/packages").glob("*.xml")):
        root = ET.parse(path).getroot()
        counts.update(
            icon.attrib["name"] for icon in root.iter("{*}generic-icon") if "name" in icon.attrib
        )
    return counts


def dolphin_usage(source, known):
    if source is None:
        executable = shutil.which("dolphin")
        if not executable:
            return Counter(), "Dolphin was unavailable for this run."
        # With a system package only, use embedded ASCII and UTF-16 icon names
        # as presence hints. The source mode counts actual static references.
        contents = Path(executable).read_bytes()
        names = set()
        for text in (contents.decode("ascii", errors="replace"),
                     contents.decode("utf-16-le", errors="replace")):
            names.update(re.findall(r'[a-zA-Z0-9][a-zA-Z0-9_.-]+', text))
        return Counter(names & known), (
            "Dolphin counts in this run are presence hints from its installed executable. "
            "Pass `--dolphin-source` for source reference counts."
        )

    counts = Counter()
    for path in sorted((source / "src").rglob("*")):
        if path.suffix not in {".cpp", ".h", ".rc", ".ui"}:
            continue
        text = path.read_text()
        if path.suffix in {".rc", ".ui"}:
            counts.update(XML_ICON.findall(text))
        else:
            counts.update(THEME_ICON.findall(text))
            counts.update(FOLDER_CHOICE.findall(text))
            for action in STANDARD_ACTION.findall(text):
                key = STANDARD_ACTION_ICONS.get(action.lower())
                if key:
                    counts[key] += 1
    revision = subprocess.run(
        ["git", "-C", str(source), "describe", "--tags", "--always"],
        capture_output=True, text=True, check=False,
    ).stdout.strip()
    if revision:
        return counts, (
            f"Dolphin references come from [KDE Dolphin `{revision}`]"
            f"(https://invent.kde.org/system/dolphin/-/tree/{revision})."
        )
    return counts, "Dolphin references come from the supplied source tree."


def reference_order(path):
    size_dir = path.parent.name
    if size_dir == "scalable":
        return (0, 0, str(path))
    native_size, _, scale = size_dir.partition("@")
    distance = abs(int(native_size) - 48) if native_size.isdecimal() else 100
    return (1 if not scale else 2, distance, str(path))


def breeze_icons(breeze):
    icons = {}
    for context in CONTEXTS:
        references = {}
        paths = (path for path in (breeze / context).rglob("*")
                 if path.suffix in ICON_SUFFIXES)
        for path in sorted(paths, key=reference_order):
            if path.is_file():
                references.setdefault(path.stem, path)
        icons[context] = references
    return icons


def pixel2000_icons():
    locations = {}
    for path in sorted(THEME.glob("*/*/*")):
        if path.suffix in ICON_SUFFIXES and path.is_file():
            locations.setdefault(path.stem, {}).setdefault(path.parent.name, path)
    return locations


def report(breeze, source):
    references = breeze_icons(breeze)
    shipped = pixel2000_icons()
    desktop = desktop_usage()
    mime = mime_usage()
    dolphin, source_note = dolphin_usage(source, {key for group in references.values() for key in group})
    missing = {
        context: [key for key in keys if context not in shipped.get(key, {})]
        for context, keys in references.items()
    }
    total = sum(map(len, missing.values()))
    lines = [
        "# Non-app icons still to draw", "",
        f"{total} Breeze icon names lack a Pixel2000 file in the corresponding context.",
        "Generated by `tools/list-missing-icons.py`.", "",
        "Priority is the sum of installed launcher `Icon=` references, MIME "
        "`generic-icon` declarations and Dolphin UI references. Ties favor Dolphin, "
        "then MIME usage, then the icon key. These counts describe references in "
        "the available data. Some icons are selected dynamically at runtime.",
        "", source_note, "", BRIEF.rstrip(), "",
    ]
    for context, keys in missing.items():
        lines += [f"## {context} ({len(keys)})", ""]
        order = sorted(keys, key=lambda key: (
            -(desktop[key] + mime[key] + dolphin[key]), -dolphin[key], -mime[key], key,
        ))
        for key in order:
            reference = references[context][key]
            lines += [
                f"### {key}", "",
                f"- **Icon key:** `{key}` → `Pixel2000/scalable/{context}/{key}.svg`",
                f"- **Original icon to look at:** `{reference}`",
                f"- **References:** launchers {desktop[key]}, MIME {mime[key]}, Dolphin {dolphin[key]}",
            ]
            target = reference.resolve().stem
            if target != key:
                lines.append(f"- **Breeze alias:** `{target}`")
            if key in shipped:
                paths = ", ".join(f"`{path.relative_to(ROOT)}`" for path in shipped[key].values())
                lines.append(f"- **Existing Pixel2000 key:** {paths}")
            lines.append("")
    return "\n".join(lines), total


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--breeze", type=Path, default=Path("/usr/share/icons/breeze"))
    parser.add_argument("--dolphin-source", type=Path, help="path to a Dolphin source checkout")
    parser.add_argument("--output", type=Path, default=ROOT / "docs/ICONS-TODO.md")
    options = parser.parse_args()
    if not options.breeze.is_dir():
        parser.error(f"Breeze icon directory does not exist: {options.breeze}")
    if options.dolphin_source and not (options.dolphin_source / "src").is_dir():
        parser.error("--dolphin-source must point to a Dolphin checkout containing src/")
    content, total = report(options.breeze, options.dolphin_source)
    options.output.write_text(content)
    print(f"{total} missing icon keys across {len(CONTEXTS)} contexts -> {options.output}")


if __name__ == "__main__":
    main()
