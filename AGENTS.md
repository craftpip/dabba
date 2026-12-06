# Pixel2000 agent instructions

- Read [`docs/DESIGN.md`](docs/DESIGN.md) before creating or editing any icon.
- The theme must be complete: every Breeze icon name and every installed
  app's icon resolves to Pixel2000, as a drawing or an alias link. Ranked lists
  set the order of work, never the scope. Track progress with
  `python3 tools/coverage.py`; the work is done when it exits 0.
- Every icon here is drawn from scratch on the pixel grid. Never copy, trace,
  rasterize or auto-convert artwork from another icon theme or app. Look at the
  real icon for reference, then draw it yourself.
- Pixelated but sharp: whole grid cells, solid colors, stepped edges. No blur,
  embedded bitmaps, fractional coordinates or smooth strokes.
- Draw lettering separately on the grid and check it at 24 and 32 px.
- Only right-side system tray indicators use the flat white treatment, and
  they must also work on light panels (see "Light and dark panels").
- This is a public theme. Draw only icon keys that other people's installs
  use: names shipped by packages, Flatpaks, Snaps or public web apps. Never
  draw for launchers that exist only on the owner's machine, such as personal
  scripts, numbered local builds, or web apps pointed at self-hosted servers.
  Those go in the `PERSONAL` list in `tools/list-missing-apps.py`.

## Development website: one address

- The owner's review site is **http://127.0.0.1:8765/**. Use this address
  consistently in tools, Compose, documentation, and reports. Do not start a
  second review site on another port.
- Run `docker compose up -d` (or `python3 tools/review-server.py --port 8765`).
  Serve `site/` and `Pixel2000/` live. Never use `python -m http.server` from
  `_site/` for review: the builder deletes and recreates that directory, leaving
  the server attached to a deleted directory.
- The site root is the public homepage (`site/index.html`). The icon
  explorer, with the review controls, is the desktop demo at
  **http://127.0.0.1:8765/desktop/** (`site/desktop/`).
- Before reporting a website change, verify the exact URL the owner uses
  returns the expected content. Check the running server and its served
  directory instead of assuming a documented command is what is running.
- `_preview/` artifacts do not appear in the explorer. Show requested icon
  samples in the existing explorer. Do not add separate sample pages, windows,
  or desktop shortcuts unless the owner explicitly asks for them.

## File type icons

- Make the file's purpose recognizable at a glance. Give the main symbol
  the strongest visual emphasis and use format letters as a secondary cue.
  Use contrast and detail to show what matters at small sizes.
- Use Markdown as a reference for clear, playful pixel art, especially for
  formats used by agents. Keep the drawing style consistent across the set.
  Use distinct silhouettes when they help tell types apart, such as a page
  for writing, a ledger for spreadsheets, or a pouch for archives.

## Light and dark panels

Panels and launchers can be light or dark. Every one-colour icon has to read
on both: the tray indicators in `status/`, every `-symbolic` icon, and the
monochrome `actions/` glyphs shown in panels, menus and the launcher. Don't
draw a second "dark" copy. Use Plasma's colour-scheme stylesheet, so one file
takes the panel's text colour wherever it's shown:

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 22 22" shape-rendering="crispEdges">
  <style id="current-color-scheme" type="text/css">
    .ColorScheme-Text { color: #ffffff; }
    .ColorScheme-NegativeText { color: #da4453; }
    .ColorScheme-PositiveText { color: #27ae60; }
    .ColorScheme-Highlight { color: #3daee9; }
  </style>
  <path class="ColorScheme-Text" fill="currentColor" d="M3 8h8v1H3z"/>
</svg>
```

- The glyph's main shape uses `class="ColorScheme-Text" fill="currentColor"`.
  Keep `#ffffff` as the default colour, so the icon still shows white where
  nothing recolours it.
- Accents that carry meaning (a muted red cross, a charging green bolt, a
  selection blue) use `ColorScheme-NegativeText`, `-PositiveText` or
  `-Highlight` with `fill="currentColor"`. Never hard-code a fill on those
  parts.
- The pixel rules don't change: whole cells, `shape-rendering="crispEdges"`,
  no opacity or blur. Leave one colour per part; don't add shading that
  only works on one background.
- Check every converted icon on black, on the light panel grey `#d4d0c8` and
  on white, at 16, 22 and 24 px. Render the text colour as black for the
  light check. Save the sheet as `_preview/fix-panel-<name>.png`.
- GNOME and other GTK desktops recolour icons whose names end in `-symbolic`.
  Keep those files one colour plus the accent classes above.
- `python3 tools/adaptive-mono.py` adds the stylesheet to every one-colour
  glyph that lacks it, without moving a pixel (`--check` only lists them).
  Run it after drawing a tray or `-symbolic` icon. `tools/check-icons.py`
  fails any one-colour glyph without the stylesheet.
- The site draws these glyphs in the colour of whatever they sit on (the
  `m` flag in `icons.json`), so the explorer, tray and Properties show the
  light and dark versions.

## Rules for fixes

Follow these whenever you change an icon that already exists, whether the
change comes from a review, a failed check or a bug.

**Scope**
- Change only the icons the fix names. Don't restyle, recolor or "improve"
  icons nearby while you're there.
- Edit the existing pixels. Don't redraw from scratch unless the fix asks for
  it. Keep the silhouette, palette and shading unless they are the problem.
- Never fix an icon by blurring, anti-aliasing, scaling, adding opacity or
  copying from the original artwork. A fix follows the same drawing rules as a
  new icon.
- Leave uncommitted changes you didn't make alone. Never stage them and never
  revert them.

**Names and files**
- App icons never use a name ending in `-symbolic`, and never use a name that
  already exists in another `Pixel2000/scalable/*` folder. Icon lookup goes by
  name, so a clash replaces the other icon everywhere.
- If two icons clash, the tray (`status/`), `places/`, `mimetypes/` and
  `actions/` icon wins. Move the app icon to a new, specific key, for example
  `driver-manager`, with `git mv`.
- Every app that loses its key goes in the "Needs a launcher override" list in
  `docs/APPS-TODO.md`, with its `.desktop` file and the new key. Never edit
  `.desktop` files or anything outside this repo.
- When you rename or remove an icon, search the repo for the old name
  (`site/`, `README.md`, `docs/`, `tools/`) and update every reference.
- Delete an icon only when a fix says so. Use `git rm` and name the file in
  the commit message.

**Lettering fixes**
- Make strokes 2 px wide, with 1 px gaps between letters. Counters (the holes
  in O, A, B, D, P and R) must be closed.
- Use at most 4 letters on the 32 grid. If the word doesn't fit, shorten it or
  use a symbol.
- The label must read correctly at 24 and 32 px, on light and dark
  backgrounds.

**Contrast fixes**
- An icon must stand out on white, on the desktop blue `#3a6ea5` and on black.
- The outline must stay darker than the fill next to it. If a dark icon
  disappears on black, lighten its body or add a light rim. Don't add a glow or
  a backplate.

**Checking every fix**
- Render a before and after contact sheet with nearest-neighbor scaling, at
  24, 32 and 96 px, on white, `#3a6ea5` and black backgrounds. Save it as
  `_preview/fix-<short-name>.png`.
- Run `python3 tools/check-icons.py`, `python3 tools/list-missing-apps.py` and
  `python3 tools/build-site.py`. All three must succeed.
- When a fix finds a new kind of mistake, add a rule to
  `tools/check-icons.py` so it can't come back. Never loosen the checker to
  make a failure pass. Add real exceptions to a named list in the script,
  with a comment explaining each one.

**Commits and reports**
- Commit fixes separately from new drawings, one commit per kind of fix, for
  example `Fix: move app icons off tray names (apport, input-keyboard,
  system-software-update)`. Don't push.
- After each fix, report what changed and why, the old and new names of any
  renamed file, the before/after sheet path, and anything you didn't fix.
- If a fix needs a choice only the owner can make, stop and ask. For example:
  which version to keep, or whether to drop an icon.

## Redo requests

Whenever the owner says "redo" something, treat every icon it covers as a fix
request and follow "Rules for fixes" above, with the steps below. It doesn't
matter how the icons are named.

**What a redo can name**
- **Marked icons**, for example "redo the marked ones". On the dev site
  (`http://localhost:8765/desktop/`, `docker compose up -d`) the owner turns
  **Review: on** and clicks icons to mark them. The Properties window has a
  "Mark this icon for review" box and a note field. A mark only means
  "look at this"; the note or the owner's request says what to do with it
  (redo, rename, drop, something else). Marks are saved in
  `review/marks.json` (git-ignored), keyed by `<folder>/<name>`:
  `{"apps/firefox": {"folder": "apps", "name": "firefox", "note": "too dark", "marked": "..."}}`.
  List them with `curl -s localhost:8765/api/review`.
- **A section**, named as on the site's group headings `<tab> › <group>`,
  for example "Apps › Internet & chat".
- **A whole tab**, such as "redo the folders" or "redo the tray".
- **Names or a pattern**, such as "redo firefox and vlc", "redo all
  steam_icon_*" or "redo everything with lettering".
- **Anything else** the owner describes. Work out the exact list from the
  repo. If you can't pin it down, show the list and ask before drawing.

Turn the request into a list of `<folder>/<name>` first. Every icon the site
shows is in the same data the site uses, with name `n`, tab `c`, group `g` and
other names `al`. For example, tab `apps` and group `Internet & chat`:
`curl -s localhost:8765/icons.json | python3 -c "import json,sys; [print(i['n']) for i in json.load(sys.stdin)['icons'] if i['c'] == 'apps' and i.get('g') == 'Internet & chat']"`
Tab ids and their folders are in `categories` in the same JSON. App groups
come from `tools/app-groups.tsv`. The file is
`Pixel2000/scalable/<folder>/<name>.svg`.

**Steps**
1. Write the list down, then group it by kind of fix (lettering, contrast,
   wrong logo, style). Each kind is one commit.
2. If the request or a mark's note says what's wrong, fix exactly that.
   Otherwise the owner doesn't like the icon as a whole: redraw it from
   scratch in the house style from `docs/DESIGN.md`, after looking at the real
   icon again. If anything is unclear or needs a choice only the owner can
   make, ask before drawing.
3. A redraw keeps each icon's file name. Don't rename or move icons as part
   of a redo. If a file is a symlink, fix the drawing it points to, and check
   that the other names sharing it still fit.
4. Render the before/after sheet for each icon, at
   `_preview/fix-redo-<name>.png`, and run the three checks from "Checking
   every fix".
5. Look at each icon on the dev site. Reload; there's no build step, because
   the site reads `Pixel2000/` live. Check 24, 32 and 96 px. For marks, the
   **Marked: N** filter shows only the marked icons.
6. Commit each kind of fix, naming the request and the icons, for example
   `Fix: redraw Apps › Internet & chat in the house style (discord,
   telegram, …)`. Don't push.
7. If the icons were marked, clear the mark only for icons you committed:
   `curl -s -X POST localhost:8765/api/review -H 'Content-Type: application/json' -d '{"folder": "apps", "name": "firefox", "redo": false}'`.
   If the server isn't running, delete the key from `review/marks.json`.
   Leave marks you skipped or asked about in place.
8. Report each icon: what was wrong, what you changed, the sheet path, and
   anything left undone, with the reason.
