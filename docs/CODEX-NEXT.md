# Next work for Codex

## The goal: a complete theme with no gaps

Pixel2000 is finished only when **every** icon name has a Pixel2000 version
and nothing ever falls back to Breeze or hicolor. That covers every app,
folder, file type, device, action, emblem, settings page, applet, status icon,
emote and symbolic name. The measuring stick is Breeze, KDE's reference theme,
plus every visible installed app:

    python3 tools/coverage.py                  # progress table, exits 1 until complete
    python3 tools/coverage.py --missing places # names still missing in one context

At the start, coverage is 12% (893 of 7,234 names). About 2,570 distinct
drawings are still needed. The other missing names are aliases: relative
symlinks to a drawing, following how Breeze links its names.

The rankings in `ICONS-TODO.md` and `ACTIONS-TODO.md` decide only the **order**
of work, never the scope. Nothing is skipped because it ranks low. Work
through it context by context, in this order:

1. places: the full folder set (Phase 3a)
2. mimetypes
3. devices and emblems
4. actions, with their own 16/22 px versions (Phase 4)
5. preferences and categories (Phase 5)
6. status: the remaining dialog, network, battery, media and other states
7. applets and apps: every KDE app Breeze ships an icon for
8. emotes and animations
9. symbolic names (see below)

**Symbolic names (2,626).** Plasma uses these as small one-colour glyphs.
When a colour drawing with the same base name exists, add
`X-symbolic.svg → X.svg` as a relative symlink, which is what the owner's
current theme does. Draw only the symbolic names that have no colour twin
(about 130), as flat pixel glyphs: dark `#232629` on transparent, using the
tray-glyph grid. Use white only for tray indicators.

**After every batch:** run `tools/coverage.py` and put its TOTAL line in the
commit message, for example `places 10.8% → 45.0%, total 12.3% → 13.4%`.
The project is done when `tools/coverage.py` exits 0.

Do Phase 0 first, using the "Rules for fixes" section in `AGENTS.md`. The
rules in `AGENTS.md` and `docs/DESIGN.md` still apply to every icon. Commit
each phase locally and do not push.

## Phase 0: fixes from the batch 1 review

The 30 KDE/system icons in commit `541a947` passed review: they are on the grid,
have 5–10 colours and a dark outline, and none was traced. Fix these before
drawing more icons:

1. **Name clashes with tray icons.** `apport`, `input-keyboard` and
   `system-software-update` now exist in both `scalable/apps/` and
   `scalable/status/`. Icon lookup goes by name, so the coloured app version can
   replace the white tray glyph on the black panel. Keep the tray glyphs and
   remove the three app copies with `git rm`. Note them under "Needs a
   launcher override" in `docs/APPS-TODO.md`, so the owner can point each app's
   `.desktop` at a new key in the kde-setup repo, outside this repo.
2. **Symbolic names.** `emblem-system-symbolic` and
   `internet-web-browser-symbolic` are shared UI glyph names that Plasma uses in
   many places, where it expects a small monochrome glyph. Move these drawings
   to `driver-manager.svg` and `web-links.svg`, and add them to the same
   "Needs a launcher override" list.
3. **Rule for every future icon.** Never save an app icon under a name ending
   in `-symbolic`, or under any name that already exists in another
   `Pixel2000/scalable/*` folder. Use the override list instead.
4. **nvtop lettering.** At 24 and 32 px, "NVTOP" reads as "NVTCP": the O is open
   and the strokes are only 1 px. Redraw the label with 2-pixel-wide strokes and
   a closed O. If five letters don't fit, use a GPU-card silhouette with a
   short "NV" label.
5. **Restore desktop links.** The dark grey globe disappears on dark
   backgrounds. Give it a lighter body or a light rim. Better still, reuse the
   blue globe style from `kubuntu-web-link`.
6. **tools/check-icons.py**
   - Skip `org.kde.neochat.tray.svg`, which is a 22×22 tray glyph.
   - Fail on any app icon whose name ends in `-symbolic`, or that also exists in
     another `scalable/` folder.
   - Fail if the artwork's longest side is under 20 px or over 30 px.
   - Fail if the icon has more than 12 colours.

## Phase 1: finish the app list

Work through every remaining section of `docs/APPS-TODO.md`. Do the "Popular
apps not installed here" and "Generic fallback icons" sections last. After
each section, run `tools/check-icons.py`, `tools/list-missing-apps.py` and
`tools/build-site.py`, and render a contact sheet in `_preview/`.

## Phase 2: list the missing non-app icons

Write `tools/list-missing-icons.py`. For each context, list the names Breeze
has (`/usr/share/icons/breeze`) that Pixel2000 lacks:

- `places`
- `mimetypes`
- `devices`
- `actions`
- `emblems`
- `categories`

Rank the names by how often KDE uses them. A name that appears in a `.desktop`
`Icon=`, in `/usr/share/mime/packages/*.xml` `generic-icon`, or in Dolphin's
UI ranks higher. Write the result to `docs/ICONS-TODO.md`, with the same brief
and layout as `APPS-TODO.md`. Then stop for review.

## Phase 2b: fix the inventory before Phase 3

The owner reviewed `e4a9b00`, and the inventory can't drive Phase 3 yet. Only
146 of its 5,317 names have any reference. The remaining 5,171 are sorted
alphabetically, so the list doesn't show what to draw first. Fix
`tools/list-missing-icons.py` as follows, then stop for review again.

1. **The file-type ranking misses the main signal.** `application-pdf` shows
   "MIME 0", and only 7 of the 479 file types have any reference at all. A file
   type's icon name comes from the type name itself, so `application/pdf`
   becomes `application-pdf`. `generic-icon` is only the fallback. Count:
   - every type in `/usr/share/mime/types` (and the `<icon name>` overrides),
     mapped to its icon name, as a MIME reference
   - **files on disk**: how many files of each type exist under `~/Desktop`,
     `~/Documents`, `~/Downloads`, `~/Pictures`, `~/Music`, `~/Videos` and
     `~/space`. Detect types by extension through the shared MIME database
     (Python `mimetypes` with the system database is fine). Skip hidden
     folders, `node_modules`, `.git`, venvs and build folders. Write **counts
     only**. Never write file names or paths into the repo.
   Rank file types by files on disk first, then by MIME references.
2. **Leave out names Pixel2000 already has in any folder.** 86 entries carry
   an "Existing Pixel2000 key" line, for example `network-wireless-symbolic` in
   `status/`. Lookup goes by name, not folder, so they are already covered, and
   drawing them again breaks the name-clash rule in `AGENTS.md`.
3. **Move every `-symbolic` name out of the main list.** That's 2,431 names.
   Symbolic icons are one-colour glyphs that Plasma recolours. They need their
   own style decision, so list them only as a count per context in an appendix.
   Don't draw them in Phases 3–5.
4. **Merge Breeze aliases.** Breeze links many names to one drawing. Resolve
   the links and list each distinct drawing once, under its main name, with
   the other names in a list. When the drawing is done, add the other names as
   relative symlinks to it in the same folder. The site already skips
   symlinks.
5. **Split the output.**
   - `docs/ICONS-TODO.md` becomes a short list for Phase 3: at most 150 entries
     across places, file types, devices and emblems, with any reference or file
     on disk, in ranked order. Put the folder colour variants (`folder-red`,
     `folder-blue` and the rest) together as one entry, "folder colour set".
   - Toolbar actions go in a separate short list for Phase 4: the 98 actions
     with references, merged by alias.
   - Everything else goes only in `docs/icons-todo.csv`, with columns for
     context, name, aliases, launchers, MIME, Dolphin, files on disk and
     Breeze path.
6. Keep the Dolphin source pinned to a tag, as it is now.

## Phase 2b review: approved, with four changes

The owner reviewed `8692e35`, and the shortlist is approved for Phase 3. The
ranking is now sensible: `image-png`, `text-x-python`, `text-x-markdown`, and
`application-pdf` at #10. Make these changes as you start Phase 3:

1. **Bad alias.** `text-x-script` lists `text-x-generic.svapplication-x-awk`
   as an alias. That name is a broken symlink that ships in Breeze itself
   (`/usr/share/icons/breeze/mimetypes/32/`), not a real icon name. In
   `list-missing-icons.py`, skip any Breeze name that contains `.sv` before
   its extension, or any character outside `[a-z0-9._+-]`.
2. **Draw the generic fallbacks first.** They are `text-x-generic`,
   `image-x-generic`, `audio-x-generic`, `video-x-generic` and
   `package-x-generic`. Each one covers hundreds of file types that have no icon
   of their own, so they help more than any single format, even though they
   rank 9th–31st. Then follow the ranked list.
3. **Aliases follow the name-clash rule.** Before adding an alias symlink,
   check that the name doesn't already exist in any `Pixel2000/scalable/*`
   folder. Extend `tools/check-icons.py` to check every symlink in the theme:
   it must be relative, point to an existing file in the same folder, and not
   clash with a name in another folder.
4. **The disk counts lean towards the owner's projects.** For example,
   `application-x-xliff` has 574 files and `text-x-kotlin` has 112. Keep the
   order, but treat it as a guide. Don't skip a type that people everywhere
   use (office documents, archives, audio, video) just because it ranks low
   here.

## Phase 3a: the full folder set (do this first in Phase 3)

When you change a folder's icon in Dolphin (**Properties → click the icon →
Select Icon → Places**), KDE lists every folder icon the theme has. Pixel2000
has only 24 places icons. Breeze has 90 standard non-symbolic folder names,
so the picker would show a mix of pixel folders and smooth Breeze ones. Draw
all 72 missing names so the picker is entirely Pixel2000.

**How to draw them**
- Start every folder from `Pixel2000/scalable/places/folder.svg`. Copy its
  pixels exactly, including the outline, tab, shading and size, so the whole
  set lines up when shown side by side.
- **Colour folders** (10): `folder-blue`, `folder-brown`, `folder-cyan`, `folder-green`, `folder-grey`, `folder-magenta`, `folder-orange`, `folder-red`, `folder-violet`, `folder-yellow`. Recolour only the
  manila body: one base tone, one light tone and one shadow tone per colour.
  Keep the outline and the step pattern unchanged. `folder-black` already
  exists; match its approach.
- **Subject folders** (49): `folder-activities`, `folder-android`, `folder-appimage`, `folder-blender`, `folder-book`, `folder-bookmark`, `folder-build`, `folder-calculate`, `folder-chart`, `folder-cloud`, `folder-comic`, `folder-crash`, `folder-database`, `folder-deb`, `folder-design`, `folder-development`, `folder-docker`, `folder-drawing`, `folder-dropbox`, `folder-extension`, `folder-flatpak`, `folder-games`, `folder-gdrive`, `folder-git`, `folder-godot`, `folder-html`, `folder-image`, `folder-image-people`, `folder-java`, `folder-language`, `folder-library`, `folder-log`, `folder-mac`, `folder-mail`, `folder-notes`, `folder-onedrive`, `folder-owncloud`, `folder-paint`, `folder-podcast`, `folder-presentation`, `folder-print`, `folder-rpm`, `folder-script`, `folder-sign`, `folder-snap`, `folder-table`, `folder-tar`, `folder-txt`, `folder-windows`. Use the base folder
  plus one emblem of about 12–14 px, drawn on the grid and centred on the
  front face, as the existing `folder-music`, `folder-pictures` and
  `folder-documents` do. Draw brand marks (git, docker, android, blender,
  godot, java, dropbox, gdrive, onedrive, owncloud, flatpak, snap, deb, rpm,
  appimage, windows, mac) as simple, recognisable pixel glyphs in their
  signature colours. Draw letter marks such as `TXT`, `HTML` and `LOG` on the
  grid, at most 3–4 letters.
- **States and special folders** (12): `folder-decrypted`, `folder-desktop`, `folder-encrypted`, `folder-favorites`, `folder-important`, `folder-locked`, `folder-open`, `folder-recent`, `folder-root`, `folder-temp`, `folder-trash`, `folder-unlocked`.
  `folder-open` is the base folder with the front flap opened. `folder-locked`
  and `folder-encrypted` get a padlock; `folder-unlocked` and
  `folder-decrypted` get an open padlock. `folder-recent` gets a clock,
  `folder-favorites` a star, `folder-important` a red `!`, `folder-temp` an
  hourglass, `folder-trash` a small bin, `folder-root` a red shield, and
  `folder-desktop` a small monitor.
- **Aliases:** `folder_html` → relative symlink to `folder-html.svg`.
- **Symbolic names:** for every `folder-*-symbolic` name in Breeze's places
  that has a matching colour drawing, add a relative symlink
  `folder-X-symbolic.svg → folder-X.svg`. The owner's current theme does the
  same. Without these links, the picker shows Breeze's flat grey glyphs beside
  the pixel folders. The name-clash rule still applies to every link.
- Don't draw the extra non-standard folders from the old base theme, such as
  amule, emule, the numbered variants, or the `-open` colour variants. No
  standard KDE app asks for those names.

**Checking**
- Make one contact sheet of every folder (all places icons) at 32 and
  48 px, on white and on Dolphin's dark background `#202326`. They must read
  as a single family.
- Run `tools/check-icons.py`, then `tools/build-site.py`. The owner can then
  install the theme and open the real picker with `kdialog --geticon Places`.

## Phase 3: icons Dolphin and the desktop show every day

Draw from the short list in `docs/ICONS-TODO.md`, in its ranked order. The list
below is only a guide to the kinds of icons to expect.

Draw in this order:

1. **File types**
   - Generic fallbacks: `text-x-generic`, `application-octet-stream`,
     `image-x-generic`, `audio-x-generic`, `video-x-generic`,
     `package-x-generic`, `text-x-script`, `application-x-executable`
   - Then the common formats that are still missing: source code (py, js, ts,
     rs, go, c, cpp, sh, json, yaml, toml, md, html, css), office (odt, ods,
     odp, pdf, epub), images (png, jpg, svg, webp, gif), archives (7z, rar,
     tar, gz, deb, appimage, iso), media (mp3, flac, ogg, mp4, mkv, webm), and
     fonts (ttf, otf)
   - Draw the lettering on the page, as the existing ZIP, XLSX and DOCX icons do.
2. **Places**: any folders still missing, such as `folder-download`,
   `folder-git`, `folder-cloud`, `folder-temp`, `folder-favorites`,
   `folder-open`, `folder-locked`, `folder-remote`, `network-workgroup`,
   `user-desktop` and `user-home`.
3. **Devices**
   - Drives: `drive-removable-media-usb`, `drive-optical`, `drive-harddisk-ssd`
     (and other harddisk variants), `media-optical`, `media-flash`
   - Phones and screens: `phone`, `computer`, `computer-laptop`,
     `video-display`
   - Peripherals: `input-mouse`, `input-gaming`, `audio-headphones`,
     `camera-photo`, `printer`, `scanner`
4. **Emblems**: these are drawn small, on 8–12 px of the grid in a corner.
   `emblem-symbolic-link`, `emblem-locked`, `emblem-shared`,
   `emblem-favorite`, `emblem-important`, `emblem-unreadable`,
   `emblem-mounted`, `emblem-unmounted`.

## Phase 4: toolbar and menu actions (16, 22 and 24 px)

Pixel2000 has only 6 action icons. Draw the actions that Dolphin, Kate, Konsole
and the Plasma menus show:

- **Navigation**: `go-previous`, `go-next`, `go-up`, `go-home`, `view-refresh`
- **Clipboard and undo**: `edit-copy`, `edit-cut`, `edit-paste`,
  `edit-delete`, `edit-undo`, `edit-redo`, `edit-find`, `edit-rename`
- **Files and folders**: `document-new`, `document-open`, `document-save`,
  `document-save-as`, `document-properties`, `folder-new`, `list-add`,
  `list-remove`
- **Windows and views**: `configure`, `application-menu`, `window-close`,
  `view-split-left-right`, `view-preview`, `view-hidden`, `zoom-in`,
  `zoom-out`
- **Session and power**: `system-run`, `system-search`, `system-lock-screen`,
  `system-log-out`, `system-shutdown`, `system-reboot`, `system-suspend`

These are small, so draw a separate 16×16 version in `16x16/actions/` and a
22×22 version in `22x22/actions/` (add the directories to `index.theme`), as
well as the scalable one. Use the classic toolbar look: coloured glyphs with a
1 px dark outline, not white.

## Phase 5: System Settings and the Kickoff menu

- System Settings page icons, the `preferences-*` names: appearance, colours,
  fonts, display, power, sound, keyboard, mouse, shortcuts, notifications,
  users, network, bluetooth, printers, region, accessibility, and so on.
- Kickoff category icons, the `applications-*` names: internet, office,
  graphics, multimedia, development, games, system, utilities, education,
  science, other.

## Phase 6: release polish

- Hand-draw separate 16×16 and 24×24 versions of the 40 most-seen app icons,
  wherever the 32-grid version gets muddy when shrunk.
- In `README.md`, add a coverage table showing how many icons each folder has.
- In the showcase site, add tabs for the new emblems, categories and settings
  folders. To do that, add the folders to `CATEGORIES` in `tools/build-site.py`
  and their tab icons in `site/app.js`.
- Run `tools/check-icons.py` across every folder, not only `apps/`.
