#!/usr/bin/env python3
"""Draw the showcase site's frame pieces from the Pixel2000 Plasma pack.

The site's panel, popups and window edges copy the pack's Plasma style and
window decoration: 4 px art pixels, a black one-pixel outline and stepped
corners. Each frame is a small SVG used as a CSS border-image (9-slice).

    python3 tools/site-chrome.py      # writes site/chrome/*.svg
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'site' / 'chrome'


def pill(n):
    """Corner insets for round ends on an n-cell bar (as the pack's panel)."""
    r, out = n / 2, []
    for cy in range(n // 2):
        d = r - (cy + 0.5)
        reach = ((r - 0.3) ** 2 - d * d) ** 0.5 if (r - 0.3) ** 2 > d * d else 0
        inset = max(0, int(-(-(r - reach - 0.5) // 1)))
        if inset == 0:
            break
        out.append(inset)
    return out


def frame(size, corner, fill, outline, cell):
    """size x size cells; corner insets per row; 1-cell outline; fill inside."""
    def inset(i):
        return corner[i] if i < len(corner) else 0

    def inside(x, y):
        if not (0 <= x < size and 0 <= y < size):
            return False
        cx, cy = min(x, size - 1 - x), min(y, size - 1 - y)
        return cx >= inset(cy) and cy >= inset(cx)

    rects = []
    for y in range(size):
        x = 0
        while x < size:
            def colour(x):
                if not inside(x, y):
                    return None
                edge = any(not inside(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
                return outline if edge else fill
            c = colour(x)
            x2 = x + 1
            while x2 < size and colour(x2) == c:
                x2 += 1
            if c:
                rects.append(f'<rect x="{x * cell}" y="{y * cell}" width="{(x2 - x) * cell}" height="{cell}" fill="{c}"/>')
            x = x2
    px = size * cell
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{px}" height="{px}" viewBox="0 0 {px} {px}" '
            f'shape-rendering="crispEdges">{"".join(rects)}</svg>\n')


def window(cell=4):
    """The window decoration's edge, as build-pixel-decoration.py draws it:
    a 1-cell black outline with one cell cut from each corner, and a 4-step
    pixel glow that follows the cut corners (opacity per step, no blur).
    Title bar and client area stay transparent: the page fills them.
    Used as a border-image with 20 px slices and a 16 px outset."""
    corner, steps, opacity = [1], 4, [0.24, 0.15, 0.08, 0.03]
    n = 3                                   # model window, in cells
    size = n + 2 * steps

    def inset(i):
        return corner[i] if i < len(corner) else 0

    def inside(x, y):                       # window cell coordinates
        if not (0 <= x < n and 0 <= y < n):
            return False
        cx = x if x < n // 2 else n - 1 - x
        cy = y if y < n // 2 else n - 1 - y
        return cx >= inset(cy)

    def colour(gx, gy):
        x, y = gx - steps, gy - steps
        if inside(x, y):
            cx = x if x < n // 2 else n - 1 - x
            cy = y if y < n // 2 else n - 1 - y
            dh = cx - inset(cy)
            dv = cy - sum(1 for r in corner if r > cx)
            return ('#000000', 1) if min(dh, dv) == 0 else None
        for k in range(1, steps + 1):
            for dy in range(-k, k + 1):
                for dx in range(-k, k + 1):
                    if abs(dx) + abs(dy) <= k + 1 and inside(x + dx, y + dy):
                        return ('#000000', opacity[k - 1])
        return None

    rects = []
    for gy in range(size):
        for gx in range(size):
            c = colour(gx, gy)
            if c:
                op = '' if c[1] == 1 else f' fill-opacity="{c[1]}"'
                rects.append(f'<rect x="{gx * cell}" y="{gy * cell}" width="{cell}" height="{cell}" fill="{c[0]}"{op}/>')
    px = size * cell
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{px}" height="{px}" viewBox="0 0 {px} {px}" '
            f'shape-rendering="crispEdges">{"".join(rects)}</svg>\n')


def main():
    OUT.mkdir(exist_ok=True)
    pieces = {
        # Floating panel: 44 px pill, theme Window background, black outline.
        'panel.svg': frame(11, pill(11), '#202326', '#000000', 4),
        # Popups (Kickoff, tray popups): big stepped corners.
        'popup.svg': frame(11, [4, 2, 1, 1], '#202326', '#000000', 4),
        # Tooltips: small stepped corners.
        'tooltip.svg': frame(5, [2, 1], '#202326', '#000000', 4),
        # Window edge (Aurorae decoration): outline only, corner cell cut.
        'window.svg': window(),
        # Task manager: focused task, hovered task (2 px cells, notched).
        'task-focus.svg': frame(3, [1], '#0c3a8f', '#1084d0', 2),
        'task-hover.svg': frame(3, [1], '#3a3f46', '#3a3f46', 2),
        # Plasma style controls: push button, field, hovered list item.
        'button.svg': frame(3, [1], '#2c3036', '#000000', 2),
        'button-hover.svg': frame(3, [1], '#3a3f46', '#1084d0', 2),
        'button-pressed.svg': frame(3, [1], '#16181b', '#000000', 2),
        'field.svg': frame(3, [1], '#121417', '#000000', 2),
        'item-hover.svg': frame(3, [1], '#15284a', '#1084d0', 2),
        'item-selected.svg': frame(3, [1], '#0c3a8f', '#1084d0', 2),
    }
    for name, svg in pieces.items():
        (OUT / name).write_text(svg)
    print('wrote', ', '.join(pieces), 'to', OUT)


if __name__ == '__main__':
    main()
