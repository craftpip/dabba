# Work sessions

The remaining work is split into small sessions so each one fits in a single
usage window. **Do exactly one session per run**: draw it, validate it, commit
it, tick its box below, then stop.

Status when this plan was written: coverage **46.5%** (3,306 of 7,105 Breeze
names). About 1,770 distinct drawings and 1,589 symbolic names are left.

**How to run a session**
1. List the session's names:
   `python3 tools/coverage.py --missing <context>`, filtered by the session's
   name prefixes. Draw one picture per distinct drawing and add the other names
   as relative symlinks (see `docs/ICONS-TODO.md` and `docs/icons-todo.csv` for
   aliases).
2. Follow `AGENTS.md` and `docs/DESIGN.md`.
3. Run `python3 tools/check-icons.py` and `python3 tools/build-site.py`, and
   save a contact sheet in `_preview/session-<id>.png`.
4. Commit locally with the coverage TOTAL line in the message, for example
   `Session A1: view actions · total 46.5% → 48.0%`. Tick the box below.
   Don't push.

From now on, actions are drawn **scalable only** (32 grid). The separate 16
and 22 px versions are already done for the toolbar actions KDE apps use
most; more small sizes come in Phase 6 polish.

---

## Fixes first

- [ ] **S0: fixes from the review of `a16eeb5`…`e40f027`**
  1. **File-type labels are too cramped.** Four-letter labels such as `DESK`
     and `PNG` merge into blobs at 24 and 32 px. Use at most 3 letters, each
     glyph at least 3 px wide with a 1 px gap between letters. Where 3
     letters can't say it, use a symbol. Re-check every file-type label at 24
     and 32 px.
  2. **Pairs that must differ are identical.** For example,
     `align-horizontal-bottom-out` and `align-vertical-bottom-out` are the same
     drawing, as are the horizontal and vertical `*-baseline` icons. Fix every
     pair where the names mean different directions or actions. Real synonyms
     with identical copies should become symlinks: `application-msword` /
     `application-vnd.ms-word`, `application-rtf` / `text-rtf`,
     `application-sql` / `text-x-sql`, `drive-harddisk-root` /
     `drive-harddisk-system`, `input-tablet` / `tablet`, and the rest.
  3. **`audio-mpeg.svg` contains a `<defs>` element.** Remove it so the file
     is plain grid art.
  4. **A few file types use a plain white page,** for example
     `application-x-kexiproject-sqlite`, `application-x-troff`, `image-jxl`,
     `audio-mpeg` and `application-x-lmdb`. Every other file type uses the
     coloured-page design with a label band. Redraw these to match.
  5. **`tools/check-icons.py` checks only `apps/`.** Make it check every
     drawing in the theme, with rules per folder:
     - viewBox `0 0 16 16` in `16x16/`, `0 0 22 22` in `22x22/`,
       `0 0 24 24` in `24x24/`, `0 0 22 22` for `status/` tray glyphs, and
       `0 0 32 32` elsewhere (16 is also fine for `-symbolic` glyphs).
     - `-symbolic` names are allowed outside `apps/`.
     - Emblems and `-symbolic` glyphs may be small.
     - No `<defs>`, `<use>`, gradients, opacity or strokes anywhere.
     - Two different names must never have identical pixels unless one is a
       symlink to the other.

## Actions (994 drawings)

- [ ] **A1:** `view-*` (103)
- [ ] **A2: drawing tools** (~175): `draw-*`, `path-*`, `node-*`, `snap-*`,
  `stroke-*`, `fill-*`, `paint-*`, `transform-*`, `selection-*`, `object-*`,
  `layer-*`, `tool-*`, `tools-*`, `color-*`, `colors-*`
- [ ] **A3: text, editing and development** (~170): `text-*`, `format-*`,
  `insert-*`, `edit-*`, `list-*`, `help-*`, `dialog-*`, `show-*`, `go-*`,
  `page-*`, `sidebar-*`, `preview-*`, `filename-*`, `quickopen-*`, `run-*`,
  `system-*`, `debug-*`, `code-*`, `vcs-*`, `svn-*`, `xml-*`, `project-*`,
  `escape-*`
- [ ] **A4: app-specific sets** (~160): `gnumeric-*`, `labplot-*`, `kstars-*`,
  `kdenlive-*`, `kt-*`, `im-*`, `office-*`
- [ ] **A5:** every remaining action, from `a` to `l`
- [ ] **A6:** every remaining action, from `m` to `z`

## Status (206 drawings)

- [ ] **ST1: input methods and chat** (~100): `fcitx-*`, `ime-*`, `pidgin-*`,
  `irc-*`, `quassel-*`, `konv*`, `state-*`, `user-*`, `call-*`, `meeting-*`
- [ ] **ST2:** every remaining status name (~106), for example audio, mic,
  network, `nm-*`, software, update, task, disk, data, security, firewall,
  temperature and rotation

## Apps (192 drawings, KDE apps Breeze ships icons for)

- [ ] **AP1:** app names from `a` to `k` (~100)
- [ ] **AP2:** app names from `k` to `z` (~92)

## Applets, settings and the rest

- [ ] **AL1: applets** (165): the `weather-*` set (52), the applet
  `preferences-*` (40), `osd-*`, `user-*`, and every `org.kde.plasma.*`
  widget icon
- [ ] **PR1: settings** (134): every `preferences-*` page (124) and the
  `applications-*` categories (10)
- [ ] **PR2: the rest** (~80): `yast-*` (33), the remaining preferences
  names, emotes (34) and the `process-working` animation (1)

## Symbolic names and finish

- [ ] **SY1: symbolic names** (1,589). Link every `X-symbolic` to `X.svg`
  when the colour drawing exists. Draw only the names that have no colour
  twin, as flat pixel glyphs: dark `#232629`, 16 or 22 grid.
- [ ] **FIN: finish.** `python3 tools/coverage.py` exits 0, and so does
  `tools/check-icons.py` across the whole theme. Rebuild the site. Do a final
  contact-sheet review of every context. Update the README coverage table.
