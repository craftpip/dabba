# Pixel2000 design decisions

These rules apply to all artwork in `Pixel2000/`. The reference look is the chunky retro pass: the MP3 player, the Ubuntu Start launcher, and the simplified pink Handy icon. Use Windows 2000–style silhouettes, hard edges, and a little stepped shading. Keep each app recognizable through its original subject, silhouette, and signature colors. Simplify small details freely; for example, Handy is a white hand on a pink tile, with the eyes and mouth removed.

## Design intent

The desktop should look like a coherent set of old-school icons, with bold silhouettes and visibly stepped edges. Draw the icon as if there were only a handful of pixels to convey the idea. Start with the original outline, main colors, and one or two recognizable details. Rebuild those as larger shapes. A downsample can be a starting point, but if the result looks like a blurry miniature or loses the subject, redraw it by hand. The MP3 player's green LCD and Handy's pink tile carry more identity than extra highlights or tiny features.

**Recognition comes first.** For a classic Windows icon, preserve the visual cues someone would remember before reading its name: manila color and stepped tab for folders, silver casing and a small lamp for a drive, and a ribbed bin with distinct empty and full states for Trash. Decorative detail can change. Do not replace a familiar metaphor with a generic badge just to make icons look more alike.

**Folders share one identity.** The plain folder uses the pale-yellow palette and stepped tab. Documents, Downloads, Music, Videos, Pictures, Templates, Public, Home, Desktop and the Dolphin Places use the same open stepped folder with a distinct motif for each destination.

## Approved Apps redraw: chunky steps, balanced stroke weights

The owner requested the entire Apps tab in the style of the existing Claude,
Chrome, MĒDU and CS2 drawings, with Obsidian as an additional reference.
Preserve those five drawings, the approved Ubuntu Start button and the
NeoChat panel indicator. Existing aliases retain their targets.

Use broad two-to-four-cell stair steps and large connected colour regions,
with a quiet one-cell silhouette rim. Main structural marks generally use
two-cell strokes, as in Claude. Do not thicken the whole drawing to make it
look more pixelated, and do not reduce important inner marks to hairlines.
Keep each app's familiar subject, brand palette and distinguishing details;
related applications may share a purposeful visual family. Draw the geometry
from scratch on the 32-cell grid. No bitmap conversion or geometric scaling.

`tools/app_art.py` contains the original paths and explicit per-key assignments;
`tools/redraw-apps.py` applies them and preserves the reference set.
`docs/APPS-REDRAW.md` records the full scope. The owner handles visual testing
and specifically requested no tests. Review sheets are generated as artifacts
by `tools/app-review-sheets.py`, not used as an automated test. Review in the
existing explorer at http://127.0.0.1:8765/. Install only when requested.

## Application launcher: Ubuntu

The owner replaced Tux with Ubuntu's Circle of Friends as the default Start
button, then requested a subtler treatment. Use the three heads and separated
embracing arcs as a compact, centred, muted-orange mark on transparency.
Keep the original whole-cell geometry and use solid `#b96d49`; do not fade it
with opacity. No filled orange roundel, rim, square tile, lettering or glow.
The symbolic companion uses the same centred mark in the panel text colour.

`apps/start-here-kde.svg` is the colour drawing; `start-here` and
`start-here-kde-plasma` continue to alias it. The three corresponding symbolic
Start-button names use the matching adaptive drawing in `places/`; they must
not point to a folder drawing. This is the default Start-button identity for
the theme and the owner's panel. Do not restore Tux, the tulip or the Plasma
logo without a new request.

## Approved expressive file-type style: apply across file types

The owner approved the expressive Markdown, TXT, PDF, PNG, ZIP and Microsoft
Word document/template pilot, including RTF, and explicitly requested this
direction for all remaining file types. Keep the 14 approved scalable drawings
unchanged; the exact reference set is in `PILOT_REFERENCES` in
`tools/redraw-file-types.py`. Apply the same principles to every other MIME
family and its existing native-size drawings, with purposeful variation.

Keep a recognizable file silhouette and give the main image enough prominence
to explain the file immediately. A meaningful symbol may overlap the paper or
extend beyond it. Use familiar file/application cues, clear subject colours,
and useful details. Avoid broad decorative shells, heavy frames, embossing,
washed-out symbols, and unrelated purposes sharing one generic drawing.
A spreadsheet is a ledger, a presentation has a chart on a screen, audio has
music/waveform cues, and archives have clear zippers or parcels. Related formats
can share a family symbol. Templates use stacked sheets. Small sizes have
separately authored whole-cell drawings, never scaled SVG geometry.

PDF keeps the familiar red PDF/Acrobat ribbon; Word keeps its familiar W.
Do not write format extensions such as TXT or DOCX on icons. Markdown retains
the purple AI sparkle, smaller gold sparkle and writing cues. The owner tried
MD lettering, rejected it, and requested its removal: do not reintroduce it.
Do not copy Markdown's AI sparkle onto unrelated types.

Review in the existing File Types explorer at **http://127.0.0.1:8765/**.
Do not add sample pages or shortcuts. A request to draw the remaining types
authorizes the repository and explorer changes; install only when requested.
`tools/redraw-file-types.py` protects the approved references and uses original
whole-cell geometry in `tools/file_type_art.py` for the remaining drawings.

## Earlier file-type review: keep the style, reduce the decoration

The owner's latest review refines the existing Pixel2000 philosophy; it does
not replace it. Keep the Windows 2000 familiarity, original pixel drawings,
recognizable format-specific symbols. The
files and their formats matter more than decorative icon artwork.

The owner approved the four examples (TXT, PDF, PNG, ZIP) as the reference for
all file types. Use standard file-icon
metaphors redrawn by hand on the pixel grid: a narrow document with text lines,
a PDF ribbon, a small picture, and a zipper. Keep the recognizable file
silhouette. No format lettering on file-type drawings: recognition comes from
the symbol. This supersedes the rejected floating-symbol trial; removing
decorative boxes does not mean removing the file's own silhouette.
The owner accepted this direction but asked for more colour: keep the file
shapes, use clearer blue text lines, a red PDF mark, blue/green/gold picture
details, and a warm archive colour. ZIP needs recognizable zipper teeth and
a visible metal pull, rather than a small key-like mark. No lettering.
Apply that philosophy to each format's purpose rather than duplicating the
four examples indiscriminately. Use meaningful symbols such as spreadsheet
grids, presentation slides, music notes, film, books, source code, and locks.
The follow-up review rejected washed-out subject colours and oversimplified
generic symbols. Keep the quiet paper and compact silhouette, but give the
subject clearer blues, greens, reds, purples and golds. Add functional detail
that explains the file, rather than extra decoration or a return to thick frames.
Different purposes need different subjects: paint uses a brush and swatches,
drafting uses a pencil and ruler, build files use tools, bug reports use a bug,
and podcasts use a microphone. Do not distinguish unrelated purposes merely by
recolouring the same generic cog or diagram. Formats with the same purpose may
still share their family's symbol.
The four approved scalable files stay unchanged during the wider redraw.
Existing native-size versions must follow the same direction, with separately
drawn small-grid details. `tools/redraw-file-types.py` contains the hand-authored
geometry and the explicit mapping of file types to their subjects.

- Remove decorative outer boxes, inset frames, and oversized coloured shells
  from file-type icons. Preserve the actual format symbol; a spreadsheet grid,
  for example, is meaningful content rather than a decorative frame.
- Flatten embossed edges and bright highlights. Use restrained versions of
  the existing format colours; plain TXT must not look highlighted or selected.
- Reduce the broad, fat appearance by removing the surrounding decoration
  and leaving transparent margins. Edit whole grid cells; never shrink the
  finished artwork with a transform or raster conversion.
- Keep format recognition clear at 24 and 32 px. Do not replace the agreed
  symbol-first family with oversized labels or invent a different design system.
- These corrections concern file types. Existing app, folder, and tray
  identities and all other project rules still apply. A directory is a folder:
  `inode-directory` aliases `places/folder.svg`, never a separate DIR drawing.

This review supersedes older instructions to put every format inside a
coloured page or label band. Older session plans are historical; they must
not reintroduce those decorations or override this refinement.

## Approved toolbar treatment: apply to the full set

The owner approved the eight-icon toolbar review set and requested this
style across the entire Toolbar tab. Preserve the approved Back, Forward,
Up, Refresh, Copy, Cut, Paste and Save drawings in all three existing grids.
The full scope is 1,396 main drawings and 740 existing 16/22 px drawings.
The complete main-key list is `_preview/toolbar-redo-scope.txt`; every size is
listed in `_preview/toolbar-all-drawings.json`.

Keep familiar Windows-style action metaphors, compact navigation arrows,
flat colours and quiet one-cell outlines. Draw small layouts independently.
Common controls use the approved composition and palette. Specialised tools
retain their meaningful geometry and directional details; edit their
existing pixels to flatten rectangular panel bevels and harmonise colour
roles. Never scale the finished artwork or replace a specialised tool with
a generic badge. Semantic colours stay clear: blue navigation, green positive
actions, red removal/cancellation, warm folders and clipboards.

One-colour formatting/action glyphs follow the panel text colour and default
to white, so they also work on light panels. The existing arrow-up/down tray
popup chevrons retain their adaptive 16-cell artwork. Keep filenames and
aliases. `tools/redraw-toolbar.py` applies the treatment and preserves the
approved reference set; `--source-revision 04066d6` uses the original house
artwork from the commit preceding the rollout, for repeatable pixel edits.

The three Dolphin view-mode buttons (`view-list-icons`, `view-list-details`,
`view-list-tree`) must have exactly equal transparent margins on both axes.
Use even artwork extents on their even canvases; do not accept a half-cell
offset or centre only one of the three buttons. Keep the grid, compact list
and tree meanings distinct.

Review in the existing Toolbar explorer at http://127.0.0.1:8765/.
Do not add separate sample pages or shortcuts. Install only when requested.

## Theme-aware exception: right-side system icons only

- The black right side of the Plasma taskbar uses **pure white (`#ffffff`) system glyphs on transparent backgrounds**. This includes volume, network, Bluetooth, battery, notifications, microphone, brightness, device indicators, and both states of the Status and Notifications chevron.
- These glyphs are flat: **no backshadow or drop shadow, no glow, no outline halo, no gradient, and no drawn background tile**. The black comes from the panel. Show muted, disconnected, charging, and similar states with a slash, fill level, gaps, or a change in glyph shape; use opacity only when needed for a disabled state.
- Treat white as a role, not a position rule by itself. A third-party app logo stays in its original palette even when shown near the right edge. App launchers, running-app icons, and file-type icons use their own fixed palettes and do not follow the panel's color scheme. The white Ubuntu mark and the white hand in Handy are parts of those original designs, not monochrome theme variants.
- Scope the white treatment to Plasma's right-side system indicators. When a glyph name is shared with another desktop surface, prefer a panel-specific asset or override and verify the shared icon doesn't unintentionally turn white elsewhere.

## Size and pixel grid

| Setting | Default | Meaning |
|---|---:|---|
| Retro artwork drawing grid | **32 × 32 pixels** | Same grid for desktop, app, file, toolbar, and emblem artwork. One viewBox unit is one drawn pixel. |
| App and file-type SVG dimensions | **256 × 256 px** | Use `width="256" height="256" viewBox="0 0 32 32"`. Each drawn pixel is 8 px at this size. |
| Generated icon artwork before outline | **27 px** on its longest side | Keep the original aspect ratio and center it optically. Leave roughly 2 px around the finished artwork. |
| Retro outline | **1 grid pixel** | Give the silhouette contrast on both dark and light backgrounds. Use 2 cells only for interior heavy structural edges. |
| Tray chevron drawing grid | **16 × 16 pixels** | White up and down chevrons with matching stepped geometry. |
| Other right-side system indicators | **22 × 22** preferred; **24 × 24** if the source uses it | Keep the native status glyph and its distinct states. Use white `#ffffff` on transparent. App logos keep their brand colors. |
| KDE theme sizing | Nominal **48 px**; range **8–512 px** | These are lookup sizes in `index.theme`, separate from the drawing grid. |

Export transparent SVGs made from filled paths and rectangles. Use `shape-rendering="crispEdges"` plus genuinely stepped geometry: that attribute alone will not turn smooth artwork into pixel art. Use flat fills, not blur, embedded bitmaps, fractional coordinates, or smooth outline strokes. If an image needs to be shown as a PNG, export at integer multiples of the drawing grid (64, 128, 256, or 512 px for a 32 px icon) with hard edges. At fractional display scaling, judge the result at the actual display size too.

## Color, detail, and composition

- **App icons:** Keep the main brand hues and familiar shape. Use roughly **4–10 visible colors** for hand-drawn icons; generated icons use **12 palette colors maximum before the outline**. Build ordinary shading in connected regions of at least **two cells**. Single-cell marks are for functional, high-contrast accents such as an LED or an eye.
- **Detail:** Reduce detail before reducing the drawing grid. Drop tiny lettering, facial features, texture, and thin decorations if they get in the way. Convert curves and slanted edges to deliberate stair steps. A brand mark should still read at **24 px**.
- **File-type icons:** Match the folded-page office family. Use blue with text lines for documents, green with a grid for spreadsheets, red-orange with a slide or screen for presentations, ochre for drawings, purple for formulas, and teal for databases. Reuse these motifs for related MIME types. Avoid adding a generic override that hides specific icons for other formats.
- **Reference examples:** Handy = pink tile and white hand; MP3 = gray portable player and green display; Chrome = red, yellow, green, and blue; Obsidian = purple crystal. Keep those identifying cues even when simplifying the drawing.

## Lettering and sharpness

- File-type icons do not carry format-name lettering. The standard file shape
  and its meaningful symbol identify the type. For lettering used elsewhere
  in the theme, draw separate grid-aligned paths; never downsample tiny text.
- Reserve a smooth, solid, high-contrast area for the label. Give lettering priority over decoration or texture. Use 2-cell-wide letter pixels for short labels if there is room; use an explicit small icon variant when the full-size lettering is too small at toolbar or list size.
- Preview at 24 and 32 px at actual size. If letters merge, become gray blobs, or require zoom to recognize, revise the glyphs or their layout before applying the icon. Take enlarged screenshots only with nearest-neighbor scaling; judge legibility at unscaled display size.

## Review before installing

1. Compare with the app's real icon and a neighboring approved icon. Check that the subject and signature colors still read and that the new version looks intentionally chunky.
2. Preview at **16, 24, 32, and 48 px** on light and dark backgrounds. Use a **128 or 256 px** preview to check the staircase edges and canvas margins.
3. Preview system icons on a **black panel** at **16, 22, and 24 px**. Check that the glyph is legible and has no backing tile or shadow. Compare both directions of the chevron and at least one alternate state for indicators that can change.
4. Verify the exact asset with `kiconfinder6 <icon-key>`. For a surprising file-type icon, check `xdg-mime query filetype <file>` first. Reopen Dolphin or refresh Plasma if a cached icon is still showing.
