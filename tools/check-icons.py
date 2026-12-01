#!/usr/bin/env python3
"""Check app artwork and validate icon symlinks throughout the theme."""

from collections import defaultdict
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

THEME = Path(__file__).resolve().parents[1] / "Pixel2000"
sys.path.insert(0, str(Path(__file__).resolve().parent))
adaptive_mono = __import__("adaptive-mono")
APPS = THEME / "scalable/apps"
ICON_SUFFIXES = {".svg", ".svgz", ".png", ".xpm"}
# Four owner-requested File Types samples: keep the removed oversized shells out.
COMPACT_MIME_SAMPLES = {
    "text-x-generic.svg", "application-pdf.svg", "image-png.svg", "application-zip.svg",
}
CROSS_CONTEXT_ALIASES = {
    # Directory MIME keys share the Places folder artwork, including the existing symbolic alias.
    "scalable/mimetypes/inode-directory.svg": "scalable/places/folder.svg",
    "scalable/mimetypes/inode-directory-symbolic.svg": "scalable/places/folder.svg",
}
START_BUTTON_ALIASES = {
    "apps/start-here.svg": "apps/start-here-kde.svg",
    "apps/start-here-kde-plasma.svg": "apps/start-here-kde.svg",
    "places/start-here-symbolic.svg": "places/start-here-kde-symbolic.svg",
    "places/start-here-kde-plasma-symbolic.svg": "places/start-here-kde-symbolic.svg",
}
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
# Letter paths in these two badge families must stay inside their label face.
# A missing translation of absolute H coordinates once smeared the lettering
# back to x=0 while still passing the generic whole-icon bounds check.
BRAND_LABEL_START = {
    **{name: 3 for name in '''AdobeAfterEffect AdobeAnimate AdobeAudition
        AdobeBridge AdobeCharacterAnimator AdobeDreamweaver AdobeFlash
        AdobeIllustrator AdobeIncopy AdobeIndesign AdobeLightroom
        AdobeLightroomClassic AdobeMediaEncoder AdobePhotoshop AdobePremierePro
        AdobePremiereRush AdobeXD'''.split()},
    **{name: 4 for name in '''jetbrains-aqua jetbrains-clion jetbrains-datagrip
        jetbrains-dataspell jetbrains-fleet jetbrains-gateway jetbrains-goland
        jetbrains-idea jetbrains-mps jetbrains-phpstorm jetbrains-pycharm
        jetbrains-rider jetbrains-rubymine jetbrains-rustrover
        jetbrains-webstorm jetbrains-writerside'''.split()},
}
# Contexts KIconLoader understands. A directory with any other Context is
# skipped by KDE, so its icons never load (Breeze files preferences/ under
# Applications for this reason).
KDE_CONTEXTS = {
    "Actions", "Animations", "Applications", "Categories", "Devices",
    "Emblems", "Emotes", "FileSystems", "International", "MimeTypes",
    "Places", "Status",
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
    artwork_index = -1
    for element in root:
        tag = element.tag.removeprefix(SVG)
        if element.tag != SVG + tag or len(element):
            raise ValueError("expected a plain SVG title, path or rectangle")
        if tag == "title" and not element.attrib:
            continue
        artwork_index += 1
        fill = element.get("fill", "").lower()
        if not FILL.fullmatch(fill):
            raise ValueError(f"{tag} requires a flat hex fill")
        colors.add(fill if len(fill) == 7 else "#" + "".join(c * 2 for c in fill[1:]))
        if tag == "path" and set(element.attrib) <= {"fill", "d", "fill-rule"}:
            if element.get("fill-rule", "nonzero") not in {"evenodd", "nonzero"}:
                raise ValueError("unsupported fill-rule")
            data = element.get("d", "")
            if PATH_DATA.fullmatch(data):
                part_points = list(path_points(data))
                label_start = BRAND_LABEL_START.get(path.stem)
                if label_start is not None and artwork_index >= label_start:
                    if any(not (7 <= x <= 25 and 8 <= y <= 26)
                           for x, y in part_points):
                        raise ValueError("brand lettering escapes its label face; translate all absolute coordinates")
                points.extend(part_points)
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
    if path.parent == APPS and any(not (1 <= x <= 31 and 1 <= y <= 31)
                                   for x, y in points):
        raise ValueError("app artwork escapes its transparent margin; check absolute lettering coordinates")
    longest = max(max(xs) - min(xs), max(ys) - min(ys))
    if not 20 <= longest <= 30:
        raise ValueError(f"longest side is {longest}px, expected 20–30px")
    if path.parent == APPS:
        colors.discard(LEGACY_OUTLINES.get(path.name))
    if len(colors) > 12:
        raise ValueError(f"uses {len(colors)} colors, expected at most 12")


def check_symlink(path, icon_folders):
    target = path.readlink()
    expected = CROSS_CONTEXT_ALIASES.get(path.relative_to(THEME).as_posix())
    if expected:
        if target.is_absolute() or path.resolve(strict=True) != (THEME / expected).resolve(strict=True):
            raise ValueError(f"directory alias must resolve to {expected}")
        return
    if target.is_absolute():
        raise ValueError("symlink target must be relative")
    if target.parent != Path("."):
        raise ValueError("symlink must point to a file in the same folder")
    try:
        resolved = path.resolve(strict=True)
    except (FileNotFoundError, RuntimeError) as error:
        raise ValueError("symlink must resolve to an existing file") from error
    if resolved.parent != path.parent.resolve() or not resolved.is_file():
        raise ValueError("symlink must resolve to a file in the same folder")
    conflicts = icon_folders.get(path.stem, set()) - {path.parent}
    if conflicts:
        folders = ", ".join(str(folder.relative_to(THEME)) for folder in sorted(conflicts))
        raise ValueError(f"alias key also exists in {folders}")


def check_index_theme():
    """Every listed directory must exist and use a context KDE knows."""
    errors, section, listed = [], None, []
    for line in (THEME / "index.theme").read_text().splitlines():
        if line.startswith("[") and line.endswith("]"):
            section = line[1:-1]
        elif section == "Icon Theme" and line.startswith("Directories="):
            listed = line.split("=", 1)[1].split(",")
        elif line.startswith("Context=") and line[8:] not in KDE_CONTEXTS:
            errors.append(f"[{section}] Context={line[8:]} is not a KDE icon context")
    errors += [f"{d} is listed but missing" for d in listed if not (THEME / d).is_dir()]
    return errors


# Markup that breaks the flat pixel-art rules, wherever it appears in a drawing.
FORBIDDEN = [
    (re.compile(r"<defs\b"), "<defs> element"),
    (re.compile(r"<use\b"), "<use> element"),
    (re.compile(r"Gradient\b"), "gradient"),
    (re.compile(r"url\(#"), "paint server reference"),
    (re.compile(r"\b(?:fill-|stroke-)?opacity\s*[=:]"), "opacity"),
    (re.compile(r"\bstroke\s*[=:]\s*[\"']?(?!none)[#\w]"), "stroke"),
    (re.compile(r"<(?:filter|image|mask|clipPath)\b"), "filter, bitmap, mask or clip"),
]


def check_markup():
    """Every drawing in the theme: flat fills only, and one-colour glyphs
    follow the panel's light or dark colour."""
    errors = []
    for path in sorted(THEME.rglob("*.svg")):
        if path.is_symlink():
            continue
        text = path.read_text()
        for pattern, what in FORBIDDEN:
            if pattern.search(text):
                errors.append(f"{path.relative_to(THEME)}: {what}")
        if adaptive_mono.needs_stylesheet(text):
            errors.append(f"{path.relative_to(THEME)}: one-colour glyph without the colour-scheme "
                          "stylesheet, so it vanishes on light or dark panels; run tools/adaptive-mono.py")
    return errors


# App icons whose real logo is itself a square, so a full tile is the logo.
# Anything else must be drawn as the emblem alone, not on a square backplate.
TILE_LOGOS = {
    # JetBrains IDE logos are black square labels over coloured square fields.
    "jetbrains-aqua", "jetbrains-clion", "jetbrains-datagrip",
    "jetbrains-dataspell", "jetbrains-fleet", "jetbrains-gateway",
    "jetbrains-goland", "jetbrains-idea", "jetbrains-mps", "jetbrains-phpstorm",
    "jetbrains-pycharm", "jetbrains-rider", "jetbrains-rubymine",
    "jetbrains-rustrover", "jetbrains-webstorm", "jetbrains-writerside",
    # Shotcut's actual application mark is a square split into blue panels.
    "org.shotcut.Shotcut",
    # These rectangles are the functional game board, chalkboard or editor.
    "bovo", "fifteenpuzzle", "kfourinline", "ksudoku", "klines", "kblocks",
    "cantor", "kbruch", "kmenuedit",
    # These apps edit an actual rectangular embroidery grid or symbol canvas.
    "kxstitch", "symboleditor",
    # A QR code card's light square is the code's meaningful quiet-zone field.
    "org.kde.qrca",
    # Adobe's app logos are coloured squares with a two-letter mark.
    "AdobeAfterEffect", "AdobeAnimate", "AdobeAudition", "AdobeBridge",
    "AdobeCharacterAnimator", "AdobeDreamweaver", "AdobeFlash", "AdobeIllustrator",
    "AdobeIncopy", "AdobeIndesign", "AdobeLightroom", "AdobeLightroomClassic",
    "AdobeMediaEncoder", "AdobePhotoshop", "AdobePremierePro", "AdobePremiereRush",
    "AdobeReader", "AdobeXD",
    # Apps whose own logo is a rounded square.
    "com.github.IsmaelMartinez.teams_for_linux", "com.logseq.Logseq",
    "com.mitchellh.ghostty", "com.teamviewer.TeamViewer", "com.vivaldi.Vivaldi",
    "cursor", "dev.warp.Warp", "dev.zed.Zed", "io.anytype.anytype",
    "io.qt.QtCreator", "net.cozic.joplin_desktop", "org.filezillaproject.Filezilla",
    "org.wezfurlong.wezterm", "wps-office2019-kprometheus",
    # The object itself is rectangular: a circuit board, a monitor, a window.
    "hwinfo", "tools-report-bug", "utilities-log-viewer",
}


def covered_cells(text):
    """Cells of the 32 grid painted by any path (rectilinear paths only)."""
    cells = set()
    for data in re.findall(r'\sd="([^"]+)"', text):
        cells |= path_cells(data)
    return cells


def path_cells(data):
    """Cells painted by one rectilinear path's data."""
    cells = set()
    if True:
        for sub in re.findall(r"M[^M]*", data):
            x = y = 0
            pts = []
            for command, args in PATH_COMMAND.findall(sub):
                nums = [int(n) for n in INTEGER.findall(args)]
                if command == "M":
                    x, y = nums[0], nums[1]
                elif command == "h":
                    x += nums[0]
                elif command == "v":
                    y += nums[0]
                elif command == "H":
                    x = nums[0]
                elif command == "V":
                    y = nums[0]
                else:
                    continue
                pts.append((x, y))
            edges = [(a, b) for a, b in zip(pts, pts[1:] + pts[:1]) if a[0] == b[0] and a[1] != b[1]]
            for cy in range(32):
                py = cy + .5
                xs = sorted(a[0] for a, b in edges if min(a[1], b[1]) < py < max(a[1], b[1]))
                for x0, x1 in zip(xs[::2], xs[1::2]):
                    cells.update((cx, cy) for cx in range(x0, x1))
    return cells


def colour_cells(text):
    """cell -> colour, painting the paths in document order."""
    grid = {}
    for fill, data in re.findall(r'<path[^>]*?fill="(#[0-9a-fA-F]+)"[^>]*?\sd="([^"]+)"', text):
        for cell in path_cells(data):
            grid[cell] = fill.lower()
    return grid


# The Obsidian icon sets the style: few colours in big flat faces, no lone
# pixels (a pixel with no same-coloured neighbour reads as noise), and an
# outline in a dark shade of the icon's own colour.
MAX_APP_COLOURS = 6
# Different app purposes must not regress to exactly the same generic drawing.
DISTINCT_APP_PURPOSES = (
    ("filelight", "juk"),                 # disk usage chart versus audio disc
    ("plasmavault", "kwalletmanager"),    # encrypted folder versus credential wallet
    ("org.kde.qrca", "kamoso"),           # QR code scanner versus camera
    ("kmines", "granatier"),              # spiked mine versus fused bomb
    ("bomber", "granatier"),              # aircraft versus bomb
    ("tools-report-bug", "driver-manager"), # insect report symbol versus processor
    ("accessories-character-map", "keyboard-input-method"), # character table versus keyboard
    ("kfontview", "accessories-text-editor"), # type inspection versus writing
    ("korg-todo", "klipper"),             # task checklist versus clipboard history
    ("kipi-panorama", "image-viewer"),    # wide panorama versus a single image
    ("preferences-desktop", "preferences-system"), # Display monitor versus system gear
    ("ktip", "activity-log-manager"),       # tip lightbulb versus history clock
    ("help-browser", "security-low"),      # lifebuoy versus security shield
    ("kmouth", "multimedia-volume-control"), # speech tool versus volume control
    ("plasma-mobile-phone", "internet-telephony"), # phone hardware versus handset
    ("org.kde.ark", "io.github.peazip.PeaZip"), # zipper archive versus pea archive
    ("ksirk", "kolf"),                    # cannon versus golf flag
    ("juk", "k3b"),                       # music library versus disc burner
)


def check_app_purposes():
    errors = []
    for left, right in DISTINCT_APP_PURPOSES:
        if colour_cells((APPS / (left + ".svg")).read_text()) == colour_cells((APPS / (right + ".svg")).read_text()):
            errors.append(f"apps: distinct purposes share the same drawing: {left}, {right}")
    return errors

# App icons drawn before that style. Each one is being redrawn; remove its
# name here when it is. Never add a new icon to this list.
LEGACY_STYLE = set((Path(__file__).resolve().parent / "legacy-style.txt").read_text().split())


# Browser web apps and extensions (chrome-<id>-Default and the like) are out
# of scope: never draw them.
BROWSER_WEBAPP = re.compile(r"(chrome|msedge|brave|chromium)-[a-p]{32}-.*")


def check_scope(path):
    if BROWSER_WEBAPP.fullmatch(path.stem):
        raise ValueError("browser web app/extension icon; these are out of scope, git rm it")


def check_style(path):
    """Fail app icons with more than MAX_APP_COLOURS colours or any lone pixel."""
    if path.stem in LEGACY_STYLE or path.is_symlink():
        return
    grid = colour_cells(path.read_text())
    colours = set(grid.values())
    if len(colours) > MAX_APP_COLOURS:
        raise ValueError(f"uses {len(colours)} colours; the house style allows {MAX_APP_COLOURS} in flat faces")
    lone = [(x, y) for (x, y), c in grid.items()
            if all(grid.get((x + dx, y + dy)) != c for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    if lone:
        raise ValueError(f"{len(lone)} lone pixel(s), first at {lone[0]}; merge each into a face of 2+ pixels")


def check_tile(path):
    """Fail app icons that sit on a full square tile (3..28 all painted)."""
    if path.stem in TILE_LOGOS or path.is_symlink():
        return
    cells = covered_cells(path.read_text())
    if all((x, y) in cells for x in range(3, 29) for y in range(3, 29)):
        raise ValueError("drawn on a square tile; draw the emblem alone, or add a real box logo to TILE_LOGOS")


# These names represent the same file type. Keep their drawings synchronized
# so reviewing one key also checks the key used by the MIME database.
MIME_EQUIVALENTS = (
    ("android-package-archive", "application-vnd.android.package-archive"),
    # Word's application cue must stay consistent across legacy, OOXML and
    # macro-enabled keys, including separately drawn native-size versions.
    ("application-msword", "application-vnd.ms-word",
     "application-vnd.ms-word.document.macroEnabled.12",
     "application-vnd.openxmlformats-officedocument.wordprocessingml.document"),
    ("application-msword-template", "application-vnd.ms-word.template.macroEnabled.12",
     "application-vnd.openxmlformats-officedocument.wordprocessingml.template"),
    # Alternate ZIP MIME names must receive the approved hanging-pull design too.
    ("application-zip", "application-x-zip-compressed"),
    ("application-rtf", "text-rtf"),
    ("application-sql", "text-x-sql"),
)

# These purposes were accidentally reduced to the same generic subject in the
# first file-type redraw. Their symbols must convey different meanings.
DISTINCT_MIME_PURPOSES = (
    ("application-x-krita", "x-office-drawing"),  # paint brush versus drafting pencil/ruler
    ("text-x-cmake", "application-toml"),  # build tools versus configuration gear
    ("text-x-apport", "application-toml"),  # bug report versus configuration
    ("application-x-godot-scene", "application-vnd.visio"),  # scene versus flowchart
    ("application-vnd.iccprofile", "application-x-godot-shader"),  # palette versus shaded object
    ("x-media-podcast", "audio-x-generic"),  # microphone versus music notes
    ("x-office-spreadsheet", "x-office-presentation"),  # ledger versus slide chart
    ("image-gif", "image-png"),  # animation cue versus still photograph
    ("android-package-archive", "application-zip"),  # installable Android app versus ZIP
    ("application-x-blender", "application-x-godot-project"),  # distinct application cues
)


def check_mime_equivalents():
    errors = []
    for first, second in DISTINCT_MIME_PURPOSES:
        folder = THEME / "scalable/mimetypes"
        left = colour_cells((folder / f"{first}.svg").read_text())
        right = colour_cells((folder / f"{second}.svg").read_text())
        if left == right:
            errors.append(f"mimetypes: different purposes share identical artwork: {first}, {second}")
    for folder in ("scalable", "16x16", "22x22", "24x24"):
        for names in MIME_EQUIVALENTS:
            drawings = {}
            for name in names:
                path = THEME / folder / "mimetypes" / f"{name}.svg"
                if path.exists():
                    root = ET.parse(path).getroot()
                    drawings[name] = [
                        (element.tag, sorted(element.attrib.items()))
                        for element in root if element.tag != SVG + "title"
                    ]
            if drawings and any(art != next(iter(drawings.values()))
                                for art in drawings.values()):
                errors.append(f"{folder}/mimetypes: equivalent MIME drawings differ: {', '.join(drawings)}")
    return errors


def check_symbolic(path):
    """Symbolic drawings use the pixel grid and adaptive foreground classes."""
    root = ET.parse(path).getroot()
    if root.get("viewBox") != "0 0 32 32" or root.get("shape-rendering") != "crispEdges":
        raise ValueError("symbolic drawing requires the crisp 32-cell grid")
    style = root.find(SVG + "style")
    if style is None or style.get("id") != "current-color-scheme":
        raise ValueError("symbolic drawing requires the panel colour-scheme stylesheet")
    if not re.search(r"\.ColorScheme-Text\s*\{\s*color:\s*#ffffff\s*;", style.text or ""):
        raise ValueError("symbolic foreground must default to white and follow the panel text colour")
    roles = {"ColorScheme-Text", "ColorScheme-NegativeText",
             "ColorScheme-PositiveText", "ColorScheme-Highlight"}
    artwork = [element for element in root if element.tag not in {SVG + "title", SVG + "style"}]
    if not artwork:
        raise ValueError("symbolic drawing contains no artwork")
    for element in artwork:
        if element.tag != SVG + "path" or set(element.attrib) != {"class", "fill", "d"}:
            raise ValueError("symbolic artwork must use plain filled pixel paths")
        if element.get("class") not in roles or element.get("fill") != "currentColor":
            raise ValueError("symbolic path must follow a foreground or semantic accent class")
        if not PATH_DATA.fullmatch(element.get("d", "")):
            raise ValueError("symbolic path requires integer M/h/v/H/V/z geometry")
        if any(not (0 <= x <= 32 and 0 <= y <= 32) for x, y in path_points(element.get("d"))):
            raise ValueError("symbolic path extends outside the 32-cell canvas")


def check_file_types():
    """Keep MIME drawings on their grids and prevent the rejected broad shells."""
    errors = []
    for path in sorted(THEME.glob("*/mimetypes/*.svg")):
        if path.is_symlink():
            continue
        try:
            root = ET.parse(path).getroot()
            size = int(root.get("viewBox", "").split()[-1])
            folder = path.parts[-3]
            expected = 32 if folder == "scalable" else int(folder.split("x")[0])
            if root.get("viewBox") != f"0 0 {expected} {expected}":
                raise ValueError(f"expected a native {expected}-cell grid")
            if root.get("shape-rendering") != "crispEdges":
                raise ValueError("file artwork must use crispEdges")
            cells = set()
            for element in root:
                if element.tag == SVG + "title":
                    continue
                if element.tag != SVG + "path" or not PATH_DATA.fullmatch(element.get("d", "")):
                    raise ValueError("file artwork must use integer filled paths, without text elements")
                cells |= path_cells(element.get("d"))
            if not cells or any(not (0 <= x < size and 0 <= y < size) for x, y in cells):
                raise ValueError("empty artwork or pixels outside the drawing grid")
            xs, ys = zip(*cells)
            margin = 4 if size == 32 else 2
            if min(xs) < margin or max(xs) >= size - margin:
                raise ValueError("file silhouette is too broad; leave transparent side margins")
            if size == 32 and (min(ys) < 3 or max(ys) >= 30):
                raise ValueError("file silhouette needs transparent top and bottom margins")
        except (OSError, ET.ParseError, ValueError, IndexError) as error:
            errors.append(f"{path.relative_to(THEME)}: {error}")
    return errors


TOOLBAR_REVIEW_NAMES = (
    "go-previous", "go-next", "go-up", "view-refresh",
    "edit-copy", "edit-cut", "edit-paste", "document-save",
)


def check_toolbar_review():
    """Catch clipped native drawings and mismatched navigation directions."""
    errors = []
    for folder, size in (("scalable", 32), ("16x16", 16), ("22x22", 22)):
        drawings = {}
        for name in TOOLBAR_REVIEW_NAMES:
            path = THEME / folder / "actions" / f"{name}.svg"
            try:
                root = ET.parse(path).getroot()
                if root.get("viewBox") != f"0 0 {size} {size}" or root.get("shape-rendering") != "crispEdges":
                    raise ValueError(f"requires a crisp native {size}-cell grid")
                for element in root:
                    if element.tag == SVG + "title":
                        continue
                    if (element.tag != SVG + "path" or set(element.attrib) != {"fill", "d"}
                            or not FILL.fullmatch(element.get("fill", ""))
                            or not PATH_DATA.fullmatch(element.get("d", ""))):
                        raise ValueError("toolbar artwork requires solid integer filled paths")
                pixels = colour_cells(path.read_text())
                if not pixels or any(x < 1 or y < 1 or x >= size-1 or y >= size-1 for x, y in pixels):
                    raise ValueError("toolbar drawing is clipped or lacks a transparent edge")
                drawings[name] = pixels
            except (OSError, ET.ParseError, ValueError) as error:
                errors.append(f"{path.relative_to(THEME)}: {error}")
        if all(n in drawings for n in ("go-previous", "go-next", "go-up")):
            left = drawings["go-previous"]
            right = {(size-1-x, y): colour for (x, y), colour in left.items()}
            up = {(size-1-y, x): colour for (x, y), colour in left.items()}
            if drawings["go-next"] != right or drawings["go-up"] != up:
                errors.append(f"{folder}/actions: Back, Forward and Up must have matching weights and directions")
    return errors


# These existing shared tray-popup chevrons intentionally use the tray's
# native 16-cell grid even though their lookup files are in scalable/actions.
ACTION_NATIVE_GRIDS = {"arrow-up": 16, "arrow-down": 16}


def check_toolbar_artwork():
    """Apply grid, native-size and adaptive-glyph checks to the whole toolbar."""
    errors = []
    for path in sorted(THEME.glob("*/actions/*.svg")):
        if path.is_symlink():
            continue
        try:
            root = ET.parse(path).getroot()
            folder = path.parts[-3]
            size = ACTION_NATIVE_GRIDS.get(path.stem, 32) if folder == "scalable" else int(folder.split("x")[0])
            if root.get("viewBox") != f"0 0 {size} {size}" or root.get("shape-rendering") != "crispEdges":
                raise ValueError(f"toolbar requires a crisp native {size}-cell grid")
            if set(root.attrib) - {"width", "height", "viewBox", "shape-rendering"}:
                raise ValueError("toolbar artwork must not use transforms, opacity or effects")
            cells, fills = set(), set()
            adaptive = root.find(SVG + "style")
            if adaptive is not None:
                if (adaptive.get("id") != "current-color-scheme" or not
                        re.search(r"\.ColorScheme-Text\s*\{\s*color:\s*#ffffff\s*;", adaptive.text or "")):
                    raise ValueError("one-colour action must follow panel text and default to white")
            for element in root:
                if element.tag in {SVG + "title", SVG + "style"}:
                    continue
                allowed = {"fill", "d", "class"} if adaptive is not None else {"fill", "d"}
                if (element.tag != SVG + "path" or set(element.attrib) - allowed or
                        not PATH_DATA.fullmatch(element.get("d", ""))):
                    raise ValueError("toolbar requires whole-cell filled paths without effects")
                fill = element.get("fill", "")
                if adaptive is not None:
                    role = element.get("class")
                    if fill != "currentColor" or role not in {"ColorScheme-Text", "ColorScheme-NegativeText", "ColorScheme-PositiveText", "ColorScheme-Highlight"}:
                        raise ValueError("adaptive toolbar paths must use a panel colour role")
                    if role != "ColorScheme-Text" and not re.search(r"\." + re.escape(role) + r"\s*\{\s*color:\s*#[0-9a-fA-F]{6}\s*;", adaptive.text or ""):
                        raise ValueError("semantic toolbar accent needs its colour-scheme definition")
                elif not FILL.fullmatch(fill):
                    raise ValueError("toolbar requires solid colours")
                fills.add(fill)
                cells |= path_cells(element.get("d"))
            if not cells or any(not (0 <= x < size and 0 <= y < size) for x, y in cells):
                raise ValueError("toolbar pixels lie outside their native grid")
            if len(fills) == 1 and adaptive is None:
                raise ValueError("one-colour toolbar glyph needs the panel colour-scheme stylesheet")
        except (OSError, ET.ParseError, ValueError, IndexError) as error:
            errors.append(f"{path.relative_to(THEME)}: {error}")
    # Outside alignment previously used the same drawing for perpendicular
    # operations. Check the actual cell directions on every shipped grid.
    for folder in ("scalable", "16x16", "22x22"):
        for edge in ("top", "bottom"):
            base = THEME / folder / "actions"
            horizontal = colour_cells((base / f"align-horizontal-{edge}-out.svg").read_text())
            vertical = colour_cells((base / f"align-vertical-{edge}-out.svg").read_text())
            if horizontal == vertical or horizontal != {(y, x): c for (x, y), c in vertical.items()}:
                errors.append(f"{folder}/actions: horizontal and vertical outside alignment guides must differ ({edge})")
    for name in ("view-list-icons", "view-list-details", "view-list-tree"):
        for folder, size in (("scalable", 32), ("16x16", 16), ("22x22", 22)):
            path = THEME / folder / "actions" / f"{name}.svg"
            if not path.exists():
                continue
            pixels = colour_cells(path.read_text())
            if pixels:
                xs, ys = zip(*pixels)
                if min(xs) + max(xs) != size-1 or min(ys) + max(ys) != size-1:
                    errors.append(f"{path.relative_to(THEME)}: centre the view-mode drawing with equal transparent margins")
    return errors


def main():
    paths = sorted(path for path in APPS.glob("*.svg") if path.name not in TRAY_EXCEPTIONS)
    links = []
    icon_folders = defaultdict(set)
    for path in THEME.rglob("*"):
        if path.is_symlink():
            links.append(path)
        if path.suffix in ICON_SUFFIXES and (path.is_symlink() or path.is_file()):
            icon_folders[path.stem].add(path.parent)
    failures = 0
    for name in sorted(COMPACT_MIME_SAMPLES):
        path = THEME / "scalable/mimetypes" / name
        cells = covered_cells(path.read_text())
        if not cells or any(x < 4 or x >= 28 or y < 4 or y >= 30 for x, y in cells):
            print(f"mimetypes/{name}: compact artwork must leave transparent margins; no oversized shell", file=sys.stderr)
            failures += 1
    # A directory is a folder, not a file format with its own MIME drawing.
    directory = THEME / "scalable/mimetypes/inode-directory.svg"
    folder = THEME / "scalable/places/folder.svg"
    if not directory.is_symlink() or directory.resolve() != folder.resolve():
        print("mimetypes/inode-directory.svg: must alias places/folder.svg", file=sys.stderr)
        failures += 1
    # KDE's default symbolic Start button previously resolved to an Activities
    # folder. Both launcher families need their own drawing and proper aliases.
    for relative in set(START_BUTTON_ALIASES.values()):
        drawing = THEME / "scalable" / relative
        if not drawing.is_file() or drawing.is_symlink():
            print(f"{relative}: default Start button requires its own launcher drawing", file=sys.stderr)
            failures += 1
    for relative, target in START_BUTTON_ALIASES.items():
        alias = THEME / "scalable" / relative
        if not alias.is_symlink() or alias.resolve() != (THEME / "scalable" / target).resolve():
            print(f"{relative}: Start button must alias {target}", file=sys.stderr)
            failures += 1
    for error in check_index_theme():
        print(f"index.theme: {error}", file=sys.stderr)
        failures += 1
    for error in check_markup():
        print(error, file=sys.stderr)
        failures += 1
    for error in check_mime_equivalents():
        print(error, file=sys.stderr)
        failures += 1
    for error in check_app_purposes():
        print(error, file=sys.stderr)
        failures += 1
    for error in check_file_types():
        print(error, file=sys.stderr)
        failures += 1
    for error in check_toolbar_review():
        print(error, file=sys.stderr)
        failures += 1
    for error in check_toolbar_artwork():
        print(error, file=sys.stderr)
        failures += 1
    for path in sorted(links):
        try:
            check_symlink(path, icon_folders)
        except (OSError, ValueError) as error:
            print(f"{path.relative_to(THEME)}: {error}", file=sys.stderr)
            failures += 1
    for path in paths:
        try:
            check(path)
            check_tile(path)
            check_style(path)
            check_scope(path)
        except (OSError, ET.ParseError, ValueError) as error:
            print(f"{path.name}: {error}", file=sys.stderr)
            failures += 1
    for path in sorted((THEME / "scalable/symbolic").glob("*.svg")):
        if path.is_symlink():
            continue
        try:
            check_symbolic(path)
        except (OSError, ET.ParseError, ValueError) as error:
            print(f"symbolic/{path.name}: {error}", file=sys.stderr)
            failures += 1
    print(f"Checked {len(paths)} app SVGs and {len(links)} symlinks: {failures} failed")
    return bool(failures)


if __name__ == "__main__":
    sys.exit(main())
