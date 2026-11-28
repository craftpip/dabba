#!/usr/bin/env python3
"""Make one-colour glyphs follow the panel's light or dark colour.

Tray indicators are drawn white and -symbolic glyphs dark, so each vanishes
on the opposite background. Plasma recolours any icon that carries its
colour-scheme stylesheet: the glyph's paths use class="ColorScheme-Text" and
fill="currentColor", and Plasma swaps in the panel's text colour (white on a
dark panel, dark on a light one). The stylesheet keeps the drawing's own
colour as the default, so the icon looks the same wherever nothing
recolours it. No pixel moves.

    python3 tools/adaptive-mono.py            # convert every eligible drawing
    python3 tools/adaptive-mono.py --check    # list them, change nothing
    python3 tools/adaptive-mono.py FILE...    # only these files

A drawing is eligible when every fill is the same black, grey or white
(a monochrome glyph). Coloured icons are left alone.
"""
import re
import sys
from pathlib import Path

THEME = Path(__file__).resolve().parents[1] / 'Pixel2000'
FILL = re.compile(r'fill="(#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?)"')
STYLE_ID = 'current-color-scheme'


def hex6(colour):
    colour = colour.lower()
    return colour if len(colour) == 7 else '#' + ''.join(c * 2 for c in colour[1:])


def mono_colour(text):
    """The single grey of a monochrome glyph, or None."""
    fills = {hex6(c) for c in FILL.findall(text)}
    if len(fills) != 1:
        return None
    colour = fills.pop()
    r, g, b = (int(colour[i:i + 2], 16) for i in (1, 3, 5))
    return colour if max(r, g, b) - min(r, g, b) < 24 else None


def needs_stylesheet(text):
    """True for a monochrome glyph that does not follow the colour scheme yet."""
    return STYLE_ID not in text and mono_colour(text) is not None


def convert(text):
    colour = mono_colour(text)
    style = (f'  <style id="{STYLE_ID}" type="text/css">'
             f'.ColorScheme-Text {{ color: {colour}; }}</style>\n')
    text = FILL.sub('class="ColorScheme-Text" fill="currentColor"', text)
    # The stylesheet goes right after <title>, or first inside <svg>.
    if '</title>' in text:
        return text.replace('</title>\n', '</title>\n' + style, 1)
    head = text.index('>', text.index('<svg')) + 1
    return text[:head] + '\n' + style.rstrip('\n') + text[head:]


def candidates(paths):
    if paths:
        return [Path(p) for p in paths]
    return sorted(p for p in THEME.rglob('*.svg') if not p.is_symlink())


def main(argv):
    check = '--check' in argv
    files = [p for p in candidates([a for a in argv if a != '--check'])
             if p.is_file() and not p.is_symlink() and needs_stylesheet(p.read_text())]
    for path in files:
        if check:
            print(path.relative_to(THEME))
        else:
            path.write_text(convert(path.read_text()))
    print(f"{len(files)} monochrome glyph(s) {'need' if check else 'now follow'} the colour scheme",
          file=sys.stderr)
    return 1 if check and files else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
