# Phase 4 toolbar action shortlist

0 missing action drawings with launcher, MIME or Dolphin references, ordered by total references with the Dolphin count breaking ties.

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
