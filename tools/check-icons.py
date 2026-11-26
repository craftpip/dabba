#!/usr/bin/env python3
"""Check that every SVG in the app icon directory uses flat, on-grid artwork."""

import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

APPS = Path(__file__).resolve().parents[1] / "Pixel2000/scalable/apps"
SVG = "{http://www.w3.org/2000/svg}"
INTEGER = re.compile(r"-?[0-9]+")
FILL = re.compile(r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})")
PATH_COMMAND = re.compile(r"([MhvHVz])([^MhvHVz]*)")
TRAY_EXCEPTIONS = {
    # NeoChat loads this named 22×22 panel indicator from the apps directory.
    "org.kde.neochat.tray.svg",
}
LEGACY_OUTLINES = {
    # The existing Dolphin drawing follows the older 12-colors-plus-outline budget.
    "org.kde.dolphin.svg": "#272431",
}
# Each move takes a coordinate pair. The remaining commands draw only
# horizontal and vertical segments, or close the current subpath.
PATH_DATA = re.compile(
    r"(?:\s*M\s*-?[0-9]+(?:\s*,\s*|\s+|(?=-))-?[0-9]+"
    r"(?:\s*[hHvV]\s*-?[0-9]+|\s*z)+)+\s*"
)


def path_points(data):
    x = y = 0
    for command, operands in PATH_COMMAND.findall(data):
        values = [int(value) for value in INTEGER.findall(operands)]
        match command:
            case "M":
                x, y = values
            case "h":
                x += values[0]
            case "H":
                x = values[0]
            case "v":
                y += values[0]
            case "V":
                y = values[0]
        yield x, y


def check(path):
    if path.name in TRAY_EXCEPTIONS:
        return
    if path.stem.endswith("-symbolic"):
        raise ValueError("app icon keys must not end in -symbolic")
    if path.parent == APPS:
        conflicts = sorted(
            folder.name for folder in APPS.parent.iterdir()
            if folder != APPS and (folder / path.name).exists()
        )
        if conflicts:
            raise ValueError(f"key also exists in scalable/{', scalable/'.join(conflicts)}")

    root = ET.parse(path).getroot()
    if root.tag != SVG + "svg" or root.get("viewBox") != "0 0 32 32":
        raise ValueError('expected an SVG with viewBox="0 0 32 32"')
    if set(root.attrib) - {"width", "height", "viewBox", "shape-rendering"}:
        raise ValueError("unsupported SVG attributes")
    for dimension in ("width", "height"):
        if dimension in root.attrib and not INTEGER.fullmatch(root.get(dimension)):
            raise ValueError(f"{dimension} must be an integer")
    points = []
    colors = set()
    for element in root:
        tag = element.tag.removeprefix(SVG)
        if element.tag != SVG + tag or len(element):
            raise ValueError("expected a plain SVG title, path or rectangle")
        if tag == "title" and not element.attrib:
            continue
        fill = element.get("fill", "").lower()
        if not FILL.fullmatch(fill):
            raise ValueError(f"{tag} requires a flat hex fill")
        colors.add(fill if len(fill) == 7 else "#" + "".join(c * 2 for c in fill[1:]))
        if tag == "path" and set(element.attrib) <= {"fill", "d", "fill-rule"}:
            if element.get("fill-rule", "nonzero") not in {"evenodd", "nonzero"}:
                raise ValueError("unsupported fill-rule")
            data = element.get("d", "")
            if PATH_DATA.fullmatch(data):
                points.extend(path_points(data))
                continue
            raise ValueError("path requires integer coordinates and M/h/v/H/V/z commands")
        if tag == "rect" and set(element.attrib) <= {"fill", "x", "y", "width", "height"}:
            box = [element.get(key, default) for key, default in
                   (("x", "0"), ("y", "0"), ("width", ""), ("height", ""))]
            if all(INTEGER.fullmatch(value) for value in box):
                x, y, width, height = map(int, box)
                if width <= 0 or height <= 0:
                    raise ValueError("rectangle dimensions must be positive")
                points.extend(((x, y), (x + width, y + height)))
                continue
            raise ValueError("rectangle requires integer coordinates and dimensions")
        raise ValueError(f"unsupported element or attributes on {tag}")
    if not points:
        raise ValueError("icon contains no artwork")
    xs, ys = zip(*points)
    longest = max(max(xs) - min(xs), max(ys) - min(ys))
    if not 20 <= longest <= 30:
        raise ValueError(f"longest side is {longest}px, expected 20–30px")
    if path.parent == APPS:
        colors.discard(LEGACY_OUTLINES.get(path.name))
    if len(colors) > 12:
        raise ValueError(f"uses {len(colors)} colors, expected at most 12")


def main():
    paths = sorted(path for path in APPS.glob("*.svg") if path.name not in TRAY_EXCEPTIONS)
    failures = 0
    for path in paths:
        try:
            check(path)
        except (OSError, ET.ParseError, ValueError) as error:
            print(f"{path.name}: {error}", file=sys.stderr)
            failures += 1
    print(f"Checked {len(paths)} SVGs: {failures} failed")
    return bool(failures)


if __name__ == "__main__":
    sys.exit(main())
