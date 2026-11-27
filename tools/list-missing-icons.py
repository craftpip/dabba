#!/usr/bin/env python3
"""Inventory Breeze icons missing from Pixel2000's non-app contexts."""

import argparse
from collections import Counter, defaultdict
import csv
from dataclasses import dataclass
from io import BytesIO
import mimetypes
import os
from pathlib import Path
import re
import shutil
import subprocess
import tarfile

ROOT = Path(__file__).resolve().parents[1]
THEME = ROOT / "Pixel2000"
CONTEXTS = ("places", "mimetypes", "devices", "actions", "emblems", "categories")
ICON_SUFFIXES = {".svg", ".svgz", ".png", ".xpm"}
ICON_NAME = re.compile(r"[a-z0-9._+-]+")
MIME_DB = Path("/usr/share/mime")
DOLPHIN_TAG = "v25.12.3"
SCAN_FOLDERS = ("Desktop", "Documents", "Downloads", "Pictures", "Music", "Videos", "space")
SKIP_FOLDERS = {
    "_build", "_preview", "_site", "__pycache__", "build", "cmakefiles", "dist", "env",
    "node_modules", "obj", "out", "target", "venv", "virtualenv",
}
FOLDER_COLOURS = {
    f"folder-{colour}" for colour in (
        "black", "blue", "brown", "cyan", "green", "gray", "grey", "magenta", "orange",
        "red", "violet", "yellow",
    )
}
PHASE_3_CONTEXTS = {"places", "mimetypes", "devices", "emblems"}
PHASE_3_LIMIT = 150
CSV_COLUMNS = ("context", "name", "aliases", "launchers", "MIME", "Dolphin",
               "files on disk", "Breeze path")
REPORT_FILES = ("ICONS-TODO.md", "ACTIONS-TODO.md", "icons-todo.csv")
BRIEF = """## Brief for every icon

- Look at Breeze's reference for the subject and silhouette. Draw new art by
  hand on the pixel grid and follow [DESIGN.md](DESIGN.md).
- Use a 32 × 32 grid and integer horizontal and vertical edges. Use flat fills
  and a dark outline. Draw lettering separately and check it at 24 and 32 px.
- Keep recognizable folder, file, device, action, emblem and category motifs.
  Use the flat white treatment only for right-side tray indicators.
- Add the listed aliases as relative symlinks beside their drawing.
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


def mime_associations(database):
    """Map icon keys to MIME types, keeping fallback and direct keys distinct."""
    direct = defaultdict(set)
    for mime in (database / "types").read_text().splitlines():
        if mime and not mime.startswith("#"):
            direct[mime.replace("/", "-")].add(mime)
    # update-mime-database compiles the package XML's <icon> overrides here.
    for line in (database / "icons").read_text().splitlines():
        mime, separator, key = line.partition(":")
        if separator and key:
            direct[key].add(mime)

    references = defaultdict(set, {key: types.copy() for key, types in direct.items()})
    for line in (database / "generic-icons").read_text().splitlines():
        mime, separator, key = line.partition(":")
        if separator and key:
            references[key].add(mime)
    return direct, references


def extension_types(database):
    """Read weighted extension globs from the compiled Shared MIME database."""
    globs = defaultdict(list)
    for line in (database / "globs2").read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        weight, mime, pattern, *flags = line.split(":")
        if not pattern.startswith("*.") or any(char in pattern[2:] for char in "*?[]"):
            continue
        suffix = pattern[1:]
        case_sensitive = "cs" in flags
        key = suffix if case_sensitive else suffix.lower()
        globs[key].append((int(weight), case_sensitive, mime))

    def detect(filename):
        lower = filename.lower()
        position = filename.find(".")
        highest_weight = -1
        best = []
        while position != -1:
            suffix, folded = filename[position:], lower[position:]
            matches = [
                (weight, mime) for weight, sensitive, mime in globs.get(folded, ())
                if not sensitive or suffix == folded
            ]
            if suffix != folded:
                matches.extend(
                    (weight, mime) for weight, sensitive, mime in globs.get(suffix, ()) if sensitive
                )
            if matches:
                weight = max(match[0] for match in matches)
                if weight > highest_weight:
                    best = sorted({mime for priority, mime in matches if priority == weight})
                    highest_weight = weight
            position = filename.find(".", position + 1)
        if len(best) == 1:
            return best[0]
        if best:
            preferred = mimetypes.guess_file_type(filename)[0] if hasattr(
                mimetypes, "guess_file_type"
            ) else mimetypes.guess_type(filename)[0]
            return preferred if preferred in best else best[0]
        return None

    return detect


def disk_usage(database, outputs):
    detect = extension_types(database)
    counts = Counter()
    # Generated inventories can live inside a scanned directory. Exclude them
    # from their own counts so a first build and a rebuild give the same result.
    generated = {ROOT / "docs" / name for name in REPORT_FILES} | set(outputs)
    for location in SCAN_FOLDERS:
        root = Path.home() / location
        for directory, folders, files in os.walk(root, followlinks=False):
            parent = Path(directory)
            folders[:] = [
                name for name in folders
                if not name.startswith(".")
                and name.lower() not in SKIP_FOLDERS
                and not name.lower().startswith(("build-", "build_", "cmake-build-", "venv-"))
                and not (parent / name / "pyvenv.cfg").is_file()
            ]
            for filename in files:
                path = parent / filename
                if path in generated or path.is_symlink():
                    continue
                mime = detect(filename)
                if mime:
                    counts[mime] += 1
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

    archive = subprocess.check_output(
        ["git", "-C", str(source), "archive", "--format=tar", DOLPHIN_TAG, "src"],
        stderr=subprocess.PIPE,
    )
    counts = Counter()
    with tarfile.open(fileobj=BytesIO(archive)) as files:
        for member in files:
            suffix = Path(member.name).suffix
            if not member.isfile() or suffix not in {".cpp", ".h", ".rc", ".ui"}:
                continue
            with files.extractfile(member) as source_file:
                text = source_file.read().decode()
            if suffix in {".rc", ".ui"}:
                counts.update(XML_ICON.findall(text))
                continue
            counts.update(THEME_ICON.findall(text))
            counts.update(FOLDER_CHOICE.findall(text))
            for action in STANDARD_ACTION.findall(text):
                key = STANDARD_ACTION_ICONS.get(action.lower())
                if key:
                    counts[key] += 1
    return counts, (
        f"Dolphin references come from [KDE Dolphin `{DOLPHIN_TAG}`]"
        f"(https://invent.kde.org/system/dolphin/-/tree/{DOLPHIN_TAG})."
    )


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
            if ".sv" not in path.stem and ICON_NAME.fullmatch(path.stem) and path.is_file():
                references.setdefault(path.stem, path)
        icons[context] = references
    return icons


def pixel2000_icons():
    return {path.stem for path in THEME.rglob("*")
            if path.suffix in ICON_SUFFIXES and path.is_file()}


def priority(context, name, files, mime, dolphin, launchers):
    references = launchers + mime + dolphin
    if context == "mimetypes":
        return (-files, -mime, -dolphin, -references, name)
    return (0, -references, -dolphin, -references, name)


@dataclass(frozen=True)
class Drawing:
    context: str
    name: str
    aliases: tuple[str, ...]
    breeze_path: Path
    launchers: int
    mime: int
    dolphin: int
    files: int
    reuse: bool

    @property
    def references(self):
        return self.launchers + self.mime + self.dolphin

    @property
    def priority(self):
        return priority(self.context, self.name, self.files, self.mime, self.dolphin, self.launchers)


def symbolic(key):
    return key.endswith(("-symbolic", "-symbolic-rtl"))


def group_drawings(references, shipped):
    """Group links across Breeze sizes and give each missing icon key one owner."""
    by_name = defaultdict(list)
    omitted = Counter()
    for context, paths in references.items():
        for key, path in paths.items():
            if symbolic(key):
                if key not in shipped:
                    omitted[context] += 1
                continue
            target = path.resolve()
            by_name[key].append((context, path, target))

    groups = defaultdict(dict)
    for key, copies in by_name.items():
        context, path, target = min(copies, key=lambda item: (
            item[2].stem != key, CONTEXTS.index(item[0]),
        ))
        # The directory above the size identifies the same drawing at 16, 32,
        # 48 px and so on, even when an alias only exists at a different size.
        groups[target.parent.parent, target.stem][key] = (context, path, target)
    return groups, omitted


def inventory(breeze, source, outputs):
    references = breeze_icons(breeze)
    shipped = pixel2000_icons()
    groups, omitted = group_drawings(references, shipped)
    desktop = desktop_usage()
    dolphin, source_note = dolphin_usage(source, {key for group in references.values() for key in group})
    direct, mime = mime_associations(MIME_DB)
    disk = disk_usage(MIME_DB, outputs)
    drawings = []
    for (_, canonical), members in groups.items():
        missing = sorted(members.keys() - shipped)
        if not missing:
            continue
        main = canonical if canonical in missing else missing[0]
        context, reference, _ = members[main]
        types = set().union(*(mime[key] for key in missing))
        disk_types = set().union(*(direct[key] for key in missing))
        drawings.append(Drawing(
            context, main, tuple(key for key in missing if key != main), reference,
            sum(desktop[key] for key in missing), len(types), sum(dolphin[key] for key in missing),
            sum(disk[mime_type] for mime_type in disk_types),
            canonical in shipped or bool(members.keys() & shipped),
        ))
    return sorted(drawings, key=lambda entry: entry.priority), omitted, source_note


def markdown_row(name, context, aliases, references, path):
    names = ", ".join(f"`{key}`" for key in aliases) or "—"
    return f"| {name} | {context} | {names} | {references} | `{path}` |"


def row_counts(row):
    return tuple(sum(getattr(drawing, field) for drawing in row)
                 for field in ("files", "mime", "dolphin", "launchers"))


def row_priority(row):
    entry = row[0]
    name = entry.name if len(row) == 1 else "Folder colour set"
    return priority(entry.context, name, *row_counts(row))


def markdown_shortlist(title, description, rows, source_note):
    lines = [
        f"# {title}", "", description, "",
        "The rest of the inventory is in the [CSV](icons-todo.csv).",
        "",
        "To regenerate from the pinned release, use "
        "`python3 tools/list-missing-icons.py --dolphin-source /path/to/dolphin`.",
        "", source_note, "", BRIEF.rstrip(), "",
        "| Name | Context | Aliases or variants | Files / MIME / Dolphin / launchers | Breeze reference |",
        "|---|---|---|---:|---|",
    ]
    for row in rows:
        entry = row[0]
        counts = " / ".join(map(str, row_counts(row)))
        if entry.name in FOLDER_COLOURS and entry.context == "places":
            names = sorted(key for drawing in row for key in (drawing.name, *drawing.aliases))
            lines.append(markdown_row("Folder colour set", entry.context, names, counts, entry.breeze_path))
        else:
            lines.append(markdown_row(f"`{entry.name}`", entry.context, entry.aliases, counts, entry.breeze_path))
    return lines + [""]


def write_lists(outputs, drawings, omitted, source_note):
    phase3_output, action_output, csv_output = outputs
    phase3 = []
    actions = []
    colours = []
    for drawing in drawings:
        if drawing.reuse:
            continue
        if drawing.context == "places" and drawing.name in FOLDER_COLOURS:
            colours.append(drawing)
        elif drawing.context == "actions" and drawing.references:
            actions.append((drawing,))
        elif drawing.context in PHASE_3_CONTEXTS and (drawing.references or drawing.files):
            phase3.append((drawing,))
    if any(drawing.references or drawing.files for drawing in colours):
        phase3.append(tuple(colours))
    phase3.sort(key=row_priority)
    phase3 = phase3[:PHASE_3_LIMIT]
    listed = {drawing for row in phase3 + actions for drawing in row}
    remaining = [drawing for drawing in drawings if drawing not in listed]
    phase3_lines = markdown_shortlist(
        "Phase 3 icon shortlist",
        f"{len(phase3)} ranked entries for places, file types, devices and emblems. "
        "File types rank by on-disk file count, then MIME references. Other icons "
        "rank by total references. File counts come from local filename extensions and reflect "
        "this machine's projects. Use the ranking as a guide and include common office, archive, "
        "audio and video formats even when they rank low. "
        "The folder colour set groups variants of one folder design.",
        phase3, source_note,
    )
    phase3_lines += ["## Appendix · symbolic names", "",
                     "Remaining symbolic names are deferred pending a style decision.", "",
                     "| Context | Missing symbolic names |", "|---|---:|"]
    phase3_lines += [f"| {context} | {omitted[context]} |" for context in CONTEXTS] + [""]
    phase3_output.write_text("\n".join(phase3_lines))
    action_lines = markdown_shortlist(
        "Phase 4 toolbar action shortlist",
        f"{len(actions)} missing action drawings with launcher, MIME or Dolphin references, "
        "ordered by total references with the Dolphin count breaking ties.",
        actions, source_note,
    )
    action_output.write_text("\n".join(action_lines))
    with csv_output.open("w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(CSV_COLUMNS)
        for row in remaining:
            writer.writerow((row.context, row.name, "; ".join(row.aliases), row.launchers,
                             row.mime, row.dolphin, row.files, row.breeze_path))
    return len(phase3), len(actions), len(remaining)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--breeze", type=Path, default=Path("/usr/share/icons/breeze"))
    parser.add_argument("--dolphin-source", type=Path,
                        help=f"path to a Dolphin repository containing tag {DOLPHIN_TAG}")
    parser.add_argument("--output", type=Path, default=ROOT / "docs" / REPORT_FILES[0],
                        help="Phase 3 Markdown path and destination directory for the other lists")
    options = parser.parse_args()
    if not options.breeze.is_dir():
        parser.error(f"Breeze icon directory does not exist: {options.breeze}")
    output = options.output.resolve()
    outputs = (output, *(output.with_name(name) for name in REPORT_FILES[1:]))
    if len(set(outputs)) != len(outputs):
        parser.error("--output must have a different name from the toolbar and CSV outputs")
    try:
        drawings, omitted, source_note = inventory(options.breeze, options.dolphin_source, outputs)
    except subprocess.CalledProcessError:
        parser.error(f"could not read Dolphin tag {DOLPHIN_TAG} from --dolphin-source")
    phase3, actions, remaining = write_lists(outputs, drawings, omitted, source_note)
    print(f"{phase3} Phase 3 entries, {actions} action drawings and {remaining} CSV rows"
          f" -> {output.parent}")


if __name__ == "__main__":
    main()
