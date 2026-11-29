# Pixel2000 design decisions

These rules apply to all artwork in `Pixel2000/`. The reference look is the chunky retro pass: the MP3 player, the white tulip launcher, and the simplified pink Handy icon. Use Windows 2000–style silhouettes, hard edges, and a little stepped shading. Keep each app recognizable through its original subject, silhouette, and signature colors. Simplify small details freely; for example, Handy is a white hand on a pink tile, with the eyes and mouth removed.

## Design intent

The desktop should look like a coherent set of old-school icons, with bold silhouettes and visibly stepped edges. Draw the icon as if there were only a handful of pixels to convey the idea. Start with the original outline, main colors, and one or two recognizable details. Rebuild those as larger shapes. A downsample can be a starting point, but if the result looks like a blurry miniature or loses the subject, redraw it by hand. The MP3 player's green LCD and Handy's pink tile carry more identity than extra highlights or tiny features.

**Recognition comes first.** For a classic Windows icon, preserve the visual cues someone would remember before reading its name: manila color and stepped tab for folders, silver casing and a small lamp for a drive, and a ribbed bin with distinct empty and full states for Trash. Decorative detail can change. Do not replace a familiar metaphor with a generic badge just to make icons look more alike.

**Folders share one identity.** The plain folder uses the pale-yellow palette and stepped tab. Documents, Downloads, Music, Videos, Pictures, Templates, Public, Home, Desktop and the Dolphin Places use the same open stepped folder with a distinct motif for each destination.

## Current file-type pilot: review before any wider rollout

The latest owner request limits changes to Markdown, TXT, PDF, PNG, ZIP and
Microsoft Word document/template variants, including the RTF companion keys.
The exact 14-drawing scope is recorded in `_preview/expressive-file-pilot-scope.json`.
Iterate on that set in the existing explorer until the owner explicitly likes
it; apply the agreed direction to other files only after explicit approval.
Do not reinstall a trial or create a separate preview page or shortcut.

Keep the recognizable file silhouette, but give the image enough prominence
to explain its purpose immediately. A meaningful symbol can overlap the paper
or extend beyond it; it does not need to fit inside the paper rectangle. Keep
the overall pixel canvas crisp and reasonably compact, without heavy frames,
embossing or blur. Familiarity and expressive, purposeful detail come first.
PDF must retain the familiar red PDF/Acrobat ribbon. Do not write extension
labels such as DOCX or TXT on the drawing. The owner liked the revised pilot,
including Word's familiar W mark, and requested one further change: Markdown
should use an AI sparkle. Keep its file silhouette and writing cues, with a
prominent purple four-point sparkle overlapping the paper and a smaller gold
sparkle. This latest correction changes Markdown only; do not roll it out to
other formats or install it without the owner's next instruction.
The owner then explicitly requested **MD** lettering on Markdown, in addition
to the AI sparkles. This is a Markdown-only exception to the no-extension-label
rule. Keep its lettering on the pixel grid and readable at 24 and 32 px.

The earlier approved four were a starting point, not permanent approval of
every later iteration. All earlier constraints still apply where compatible
with this latest pilot request. `tools/redraw-file-types.py` protects these
scalable trial drawings from being overwritten by its wider generator.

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

## Theme-aware exception: right-side system icons only

- The black right side of the Plasma taskbar uses **pure white (`#ffffff`) system glyphs on transparent backgrounds**. This includes volume, network, Bluetooth, battery, notifications, microphone, brightness, device indicators, and both states of the Status and Notifications chevron.
- These glyphs are flat: **no backshadow or drop shadow, no glow, no outline halo, no gradient, and no drawn background tile**. The black comes from the panel. Show muted, disconnected, charging, and similar states with a slash, fill level, gaps, or a change in glyph shape; use opacity only when needed for a disabled state.
- Treat white as a role, not a position rule by itself. A third-party app logo stays in its original palette even when shown near the right edge. App launchers, running-app icons, and file-type icons use their own fixed palettes and do not follow the panel's color scheme. The white petal in the tulip and the white hand in Handy are parts of those original designs, not monochrome theme variants.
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
