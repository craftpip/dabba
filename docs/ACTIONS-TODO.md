# Phase 4 toolbar action shortlist

34 missing action drawings with launcher, MIME or Dolphin references, ordered by total references with the Dolphin count breaking ties.

The rest of the inventory is in the [CSV](icons-todo.csv).

To regenerate from the pinned release, use `python3 tools/list-missing-icons.py --dolphin-source /path/to/dolphin`.

Dolphin references come from [KDE Dolphin `v25.12.3`](https://invent.kde.org/system/dolphin/-/tree/v25.12.3).

## Brief for every icon

- Look at Breeze's reference for the subject and silhouette. Draw new art by
  hand on the pixel grid and follow [DESIGN.md](DESIGN.md).
- Use a 32 × 32 grid and integer horizontal and vertical edges. Use flat fills
  and a dark outline. Draw lettering separately and check it at 24 and 32 px.
- Keep recognizable folder, file, device, action, emblem and category motifs.
  Use the flat white treatment only for right-side tray indicators.
- Add the listed aliases as relative symlinks beside their drawing.

| Name | Context | Aliases or variants | Files / MIME / Dolphin / launchers | Breeze reference |
|---|---|---|---:|---|
| `dialog-scripts` | actions | `amarok_scripts`, `new-command-alarm`, `scriptnew`, `view-services-scripted-amarok` | 0 / 0 / 4 / 0 | `/usr/share/icons/breeze/actions/24/dialog-scripts.svg` |
| `document-decrypt` | actions | `gpg`, `gpgsm`, `object-unlocked`, `unlock` | 0 / 0 / 3 / 0 | `/usr/share/icons/breeze/actions/32/document-decrypt.svg` |
| `show-menu` | actions | `kt-show-statusbar`, `show-dialogs` | 0 / 0 / 3 / 0 | `/usr/share/icons/breeze/actions/24/show-menu.svg` |
| `map-globe` | actions | — | 0 / 0 / 0 / 3 | `/usr/share/icons/breeze/actions/24/map-globe.svg` |
| `document-encrypted` | actions | `document-encrypt`, `gtk-authentication`, `kt-encrypted`, `lock`, `object-locked` | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/32/document-encrypted.svg` |
| `documentinfo` | actions | `exifinfo`, `help-contextual`, `help-feedback`, `help-hint`, `help-latex`, `info`, `kdocumentinfo`, `kt-info-widget` | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/24/documentinfo.svg` |
| `swap-panels` | actions | — | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/24/swap-panels.svg` |
| `tag` | actions | — | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/32/tag.svg` |
| `view-choose` | actions | — | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/16/view-choose.svg` |
| `view-visible` | actions | `gnumeric-column-unhide`, `gnumeric-row-unhide`, `gnumeric-visible`, `password-show-on`, `quickview`, `show_table_column`, `show_table_row`, `visibility` | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/24/view-visible.svg` |
| `zoom` | actions | — | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/32/zoom.svg` |
| `character-set` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/character-set.svg` |
| `compass` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/32/compass.svg` |
| `description` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/description.svg` |
| `edit-clear-history` | actions | `edit-clear-all` | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/edit-clear-history.svg` |
| `edit-copy-path` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/edit-copy-path.svg` |
| `edit-select` | actions | `arrow`, `cursor-arrow`, `followmouse`, `kmousetool_on`, `labplot-cursor-arrow`, `pointer`, `preview_sel`, `select`, `selection`, `tool-pointer` | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/32/edit-select.svg` |
| `folder-add` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/folder-add.svg` |
| `folder-stash` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/folder-stash.svg` |
| `system-switch-user` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/32/system-switch-user.svg` |
| `tab-detach` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/tab-detach.svg` |
| `table` | actions | `cell_layout`, `dissociatecell`, `labplot-spreadsheet`, `tool_cellformatting`, `wizard_tabular` | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/table.svg` |
| `tools-wizard` | actions | `password-generate`, `playlist-generator`, `quickwizard` | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/tools-wizard.svg` |
| `view-calendar` | actions | `filename-year-amarok`, `go-jump-today`, `knotes_date`, `tag-events`, `view-calendar-day`, `view-media-recent`, `view-pim-calendar`, `view-resource-calendar` | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/view-calendar.svg` |
| `view-group` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/32/view-group.svg` |
| `view-presentation` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/48/view-presentation.svg` |
| `view-sort` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/32/view-sort.svg` |
| `zoom-original` | actions | `zoom-all` | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/32/zoom-original.svg` |
| `chronometer` | actions | `chronometer-lap` | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/actions/24/chronometer.svg` |
| `lighttable` | actions | — | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/actions/24/lighttable.svg` |
| `player-time` | actions | `chronometer-start` | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/actions/24/player-time.svg` |
| `system-user-prompt` | actions | — | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/actions/32/system-user-prompt.svg` |
| `system-users` | actions | — | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/actions/32/system-users.svg` |
| `tools-check-spelling` | actions | — | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/actions/24/tools-check-spelling.svg` |
