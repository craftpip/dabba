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
# Each move takes a coordinate pair. The remaining commands draw only
# horizontal and vertical segments, or close the current subpath.
PATH_DATA = re.compile(
    r"(?:\s*M\s*-?[0-9]+(?:\s*,\s*|\s+|(?=-))-?[0-9]+"
    r"(?:\s*[hHvV]\s*-?[0-9]+|\s*z)+)+\s*"
)


def check(path):
    root = ET.parse(path).getroot()
    if root.tag != SVG + "svg" or root.get("viewBox") != "0 0 32 32":
        raise ValueError('expected an SVG with viewBox="0 0 32 32"')
    if set(root.attrib) - {"width", "height", "viewBox", "shape-rendering"}:
        raise ValueError("unsupported SVG attributes")
    for dimension in ("width", "height"):
        if dimension in root.attrib and not INTEGER.fullmatch(root.get(dimension)):
            raise ValueError(f"{dimension} must be an integer")
    for element in root:
        tag = element.tag.removeprefix(SVG)
        if element.tag != SVG + tag or len(element):
            raise ValueError("expected a plain SVG title, path or rectangle")
        if tag == "title" and not element.attrib:
            continue
        if not FILL.fullmatch(element.get("fill", "")):
            raise ValueError(f"{tag} requires a flat hex fill")
        if tag == "path" and set(element.attrib) <= {"fill", "d", "fill-rule"}:
            if element.get("fill-rule", "nonzero") not in {"evenodd", "nonzero"}:
                raise ValueError("unsupported fill-rule")
            if PATH_DATA.fullmatch(element.get("d", "")):
                continue
            raise ValueError("path requires integer coordinates and M/h/v/H/V/z commands")
        if tag == "rect" and set(element.attrib) <= {"fill", "x", "y", "width", "height"}:
            if all(INTEGER.fullmatch(element.get(key, default)) for key, default in
                   (("x", "0"), ("y", "0"), ("width", ""), ("height", ""))):
                continue
            raise ValueError("rectangle requires integer coordinates and dimensions")
        raise ValueError(f"unsupported element or attributes on {tag}")


def main():
    paths = sorted(APPS.glob("*.svg"))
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
