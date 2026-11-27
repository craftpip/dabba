# Phase 4 toolbar action shortlist

81 missing action drawings with launcher, MIME or Dolphin references, ordered by total references with the Dolphin count breaking ties.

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
| `edit-delete` | actions | `albumfolder-user-trash`, `bqm-rmqueue`, `delete`, `draw-eraser-delete-objects`, `entry-delete`, `group-delete`, `knotes_delete`, `remove-amarok`, `usermenu-delete` | 0 / 0 / 16 / 0 | `/usr/share/icons/breeze/actions/32/edit-delete.svg` |
| `trash-empty` | actions | — | 0 / 0 / 11 / 0 | `/usr/share/icons/breeze/actions/24/trash-empty.svg` |
| `configure` | actions | `albumfolder-properties`, `configure-toolbars`, `configure_kile`, `configure_project`, `games-config-custom`, `games-config-options`, `gtk-preferences`, `settings-configure`, `step_object_Controller` | 0 / 0 / 10 / 0 | `/usr/share/icons/breeze/actions/32/configure.svg` |
| `document-edit` | actions | `cell_edit`, `document-sign`, `edit-entry`, `edit-map`, `edit-rename`, `editimage`, `editor`, `edittext`, `entry-edit`, `gnumeric-comment-edit`, `gnumeric-link-edit`, `group-edit`, `gtk-edit`, `layer-rename`, `media-track-edit-amarok`, `open-for-editing` | 0 / 0 / 10 / 0 | `/usr/share/icons/breeze/actions/32/document-edit.svg` |
| `dialog-cancel` | actions | `cards-block`, `edit-none`, `end_of_life`, `error`, `filename-ignore-amarok`, `gtk-cancel`, `gtk-stop`, `mail-thread-ignored` | 0 / 0 / 9 / 0 | `/usr/share/icons/breeze/actions/32/dialog-cancel.svg` |
| `edit-copy` | actions | `document-duplicate`, `document-multiple`, `edit-duplicate`, `msgid2msgstr`, `specific-setup` | 0 / 0 / 9 / 0 | `/usr/share/icons/breeze/actions/24/edit-copy.svg` |
| `edit-cut` | actions | — | 0 / 0 / 9 / 0 | `/usr/share/icons/breeze/actions/24/edit-cut.svg` |
| `go-previous` | actions | `arrow-left`, `draw-arrow-back`, `go-previous-view`, `go-previous-view-page` | 0 / 0 / 9 / 0 | `/usr/share/icons/breeze/actions/32/go-previous.svg` |
| `edit-paste` | actions | — | 0 / 0 / 7 / 0 | `/usr/share/icons/breeze/actions/24/edit-paste.svg` |
| `edit-undo` | actions | `gtk-undelete-ltr` | 0 / 0 / 7 / 0 | `/usr/share/icons/breeze/actions/32/edit-undo.svg` |
| `go-next` | actions | `arrow-right`, `draw-arrow-forward`, `go-next-view`, `go-next-view-page` | 0 / 0 / 7 / 0 | `/usr/share/icons/breeze/actions/32/go-next.svg` |
| `edit-find` | actions | `edit-find-mail`, `edit-find-project`, `edit-find-user`, `filegrep`, `projectgrep`, `search`, `transsearch` | 0 / 0 / 6 / 0 | `/usr/share/icons/breeze/actions/24/edit-find.svg` |
| `tab-new` | actions | `gtk-tab-new` | 0 / 0 / 5 / 1 | `/usr/share/icons/breeze/actions/24/tab-new.svg` |
| `document-new` | actions | `document-single` | 0 / 0 / 1 / 5 | `/usr/share/icons/breeze/actions/32/document-new.svg` |
| `application-menu` | actions | `menu_new`, `preferences-other` | 0 / 0 / 5 / 0 | `/usr/share/icons/breeze/actions/32/application-menu.svg` |
| `edit-redo` | actions | `gtk-undelete-rtl` | 0 / 0 / 5 / 0 | `/usr/share/icons/breeze/actions/32/edit-redo.svg` |
| `window-close` | actions | `dialog-close`, `geany-close-all`, `gtk-close`, `gtk-no`, `kontes_close`, `tab-close`, `tab-close-other` | 0 / 0 / 5 / 0 | `/usr/share/icons/breeze/actions/32/window-close.svg` |
| `window-new` | actions | — | 0 / 0 / 4 / 1 | `/usr/share/icons/breeze/actions/24/window-new.svg` |
| `dialog-scripts` | actions | `amarok_scripts`, `new-command-alarm`, `scriptnew`, `view-services-scripted-amarok` | 0 / 0 / 4 / 0 | `/usr/share/icons/breeze/actions/24/dialog-scripts.svg` |
| `edit-select-all` | actions | `region` | 0 / 0 / 4 / 0 | `/usr/share/icons/breeze/actions/24/edit-select-all.svg` |
| `application-exit` | actions | `gtk-quit` | 0 / 0 / 3 / 1 | `/usr/share/icons/breeze/actions/32/application-exit.svg` |
| `document-decrypt` | actions | `gpg`, `gpgsm`, `object-unlocked`, `unlock` | 0 / 0 / 3 / 0 | `/usr/share/icons/breeze/actions/32/document-decrypt.svg` |
| `folder-new` | actions | `action-albumfolder-importdir2`, `albumfolder-importdir`, `albumfolder-new`, `archive-insert-directory`, `group-new`, `project_archive` | 0 / 0 / 3 / 0 | `/usr/share/icons/breeze/actions/32/folder-new.svg` |
| `list-add` | actions | `bqm-add`, `bqm-addqueue`, `contact-new`, `gtk-add`, `im-irc`, `irc-join-channel`, `lighttableadd`, `media-track-add-amarok`, `project_add`, `spinbox-increase`, `value-increase`, `zoom-in-map` | 0 / 0 / 3 / 0 | `/usr/share/icons/breeze/actions/24/list-add.svg` |
| `show-menu` | actions | `kt-show-statusbar`, `show-dialogs` | 0 / 0 / 3 / 0 | `/usr/share/icons/breeze/actions/24/show-menu.svg` |
| `view-split-left-right` | actions | — | 0 / 0 / 3 / 0 | `/usr/share/icons/breeze/actions/24/view-split-left-right.svg` |
| `map-globe` | actions | — | 0 / 0 / 0 / 3 | `/usr/share/icons/breeze/actions/24/map-globe.svg` |
| `system-run` | actions | `CVnamespace`, `gtk-execute`, `view-process-system` | 0 / 0 / 0 / 3 | `/usr/share/icons/breeze/actions/24/system-run.svg` |
| `document-close` | actions | — | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/32/document-close.svg` |
| `document-encrypted` | actions | `document-encrypt`, `gtk-authentication`, `kt-encrypted`, `lock`, `object-locked` | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/32/document-encrypted.svg` |
| `document-open-folder` | actions | — | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/32/document-open-folder.svg` |
| `document-properties` | actions | `dialog-object-properties`, `gtk-properties`, `kstars_advanced`, `practice-setup`, `tag-properties` | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/32/document-properties.svg` |
| `documentinfo` | actions | `exifinfo`, `help-contextual`, `help-feedback`, `help-hint`, `help-latex`, `info`, `kdocumentinfo`, `kt-info-widget` | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/24/documentinfo.svg` |
| `edit-select-text` | actions | — | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/24/edit-select-text.svg` |
| `process-stop` | actions | `irc-close-channel` | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/24/process-stop.svg` |
| `swap-panels` | actions | — | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/24/swap-panels.svg` |
| `tag` | actions | — | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/32/tag.svg` |
| `view-choose` | actions | — | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/16/view-choose.svg` |
| `view-filter` | actions | `dialog-filters`, `gnumeric-autofilter` | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/32/view-filter.svg` |
| `view-hidden` | actions | `gnumeric-column-hide`, `gnumeric-row-hide`, `hide_table_column`, `hide_table_row`, `hint`, `password-show-off`, `view-visible-off` | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/24/view-hidden.svg` |
| `view-preview` | actions | `convert`, `dvipng`, `fileview-preview`, `games-config-background`, `graphics`, `photo`, `photos-amarok`, `selection-make-bitmap-copy`, `viewimage`, `x-shape-image` | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/32/view-preview.svg` |
| `view-visible` | actions | `gnumeric-column-unhide`, `gnumeric-row-unhide`, `gnumeric-visible`, `password-show-on`, `quickview`, `show_table_column`, `show_table_row`, `visibility` | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/24/view-visible.svg` |
| `zoom` | actions | — | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/32/zoom.svg` |
| `zoom-in` | actions | `file-zoom-in`, `zoom-in-large` | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/32/zoom-in.svg` |
| `zoom-out` | actions | `file-zoom-out`, `zoom-out-large` | 0 / 0 / 2 / 0 | `/usr/share/icons/breeze/actions/32/zoom-out.svg` |
| `bookmarks` | actions | `bookmark-toolbar`, `bookmarks-organize` | 0 / 0 / 1 / 1 | `/usr/share/icons/breeze/actions/32/bookmarks.svg` |
| `bookmark-new` | actions | `bookmark-add-folder`, `bookmark-new-list` | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/32/bookmark-new.svg` |
| `character-set` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/character-set.svg` |
| `compass` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/32/compass.svg` |
| `description` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/description.svg` |
| `edit-clear-history` | actions | `edit-clear-all` | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/edit-clear-history.svg` |
| `edit-copy-path` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/edit-copy-path.svg` |
| `edit-reset` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/32/edit-reset.svg` |
| `edit-select` | actions | `arrow`, `cursor-arrow`, `followmouse`, `kmousetool_on`, `labplot-cursor-arrow`, `pointer`, `preview_sel`, `select`, `selection`, `tool-pointer` | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/32/edit-select.svg` |
| `edit-select-invert` | actions | `invertimage`, `tag-reset` | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/edit-select-invert.svg` |
| `folder-add` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/folder-add.svg` |
| `folder-stash` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/folder-stash.svg` |
| `go-home` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/64/go-home.svg` |
| `paint-none` | actions | `bqm-remove`, `edit-delete-remove`, `im-ban-user`, `kt-remove`, `list-remove`, `media-track-remove-amarok`, `project_remove`, `remove` | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/paint-none.svg` |
| `system-switch-user` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/32/system-switch-user.svg` |
| `tab-detach` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/tab-detach.svg` |
| `table` | actions | `cell_layout`, `dissociatecell`, `labplot-spreadsheet`, `tool_cellformatting`, `wizard_tabular` | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/table.svg` |
| `tools-wizard` | actions | `password-generate`, `playlist-generator`, `quickwizard` | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/tools-wizard.svg` |
| `view-calendar` | actions | `filename-year-amarok`, `go-jump-today`, `knotes_date`, `tag-events`, `view-calendar-day`, `view-media-recent`, `view-pim-calendar`, `view-resource-calendar` | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/view-calendar.svg` |
| `view-group` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/32/view-group.svg` |
| `view-left-close` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/32/view-left-close.svg` |
| `view-presentation` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/48/view-presentation.svg` |
| `view-refresh` | actions | `amarok_playlist_refresh`, `chronometer-reset`, `collection-rescan-amarok`, `gtk-convert`, `kt-change-tracker`, `refactor`, `refreshstructure`, `system-reboot` | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/32/view-refresh.svg` |
| `view-right-close` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/32/view-right-close.svg` |
| `view-sidetree` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/24/view-sidetree.svg` |
| `view-sort` | actions | — | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/32/view-sort.svg` |
| `zoom-original` | actions | `zoom-all` | 0 / 0 / 1 / 0 | `/usr/share/icons/breeze/actions/32/zoom-original.svg` |
| `chronometer` | actions | `chronometer-lap` | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/actions/24/chronometer.svg` |
| `document-save` | actions | `gtk-floppy`, `media-floppy`, `modified` | 0 / 1 / 0 / 0 | `/usr/share/icons/breeze/actions/32/document-save.svg` |
| `lighttable` | actions | — | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/actions/24/lighttable.svg` |
| `player-time` | actions | `chronometer-start` | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/actions/24/player-time.svg` |
| `system-lock-screen` | actions | — | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/actions/32/system-lock-screen.svg` |
| `system-log-out` | actions | `math1` | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/actions/32/system-log-out.svg` |
| `system-user-prompt` | actions | — | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/actions/32/system-user-prompt.svg` |
| `system-users` | actions | — | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/actions/32/system-users.svg` |
| `tools-check-spelling` | actions | — | 0 / 0 / 0 / 1 | `/usr/share/icons/breeze/actions/24/tools-check-spelling.svg` |
