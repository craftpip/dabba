# Pixel2000

Chunky pixel-art icons for Linux desktops, in the spirit of the classic
2000-era desktop. Every icon is drawn by hand on a 32 × 32 grid
(tray glyphs on 22 × 22) with solid colors and stepped edges, then saved as
crisp SVG.

Made for **KDE Plasma 6**.

**Browse every icon:** https://craftpip.github.io/pixel2000/

## What's in it

| Folder | Count | Contents |
|---|---:|---|
| `scalable/places` | 24 | Folders, home, desktop, trash |
| `scalable/mimetypes` + `16x16`, `24x24` | 75 | Office documents, spreadsheets, slides, archives, and more, with pixel lettering |
| `scalable/status` | 604 | Flat white tray indicators for a dark panel: volume, network, battery, Bluetooth, notifications |
| `scalable/apps` | 13 | App icons |
| `scalable/devices`, `actions` | 10 | Drives, view modes, tray chevrons |

The set is young. Icons it doesn't have yet fall back to `hicolor`. Run
Pixel2000 on its own, or set it to inherit your favorite theme by adding it
to the `Inherits=` line in `Pixel2000/index.theme`.

## Install

```sh
git clone https://github.com/craftpip/pixel2000.git
cd pixel2000
./install.sh          # copies into ~/.local/share/icons/Pixel2000
./install.sh --link   # or symlink it, for working on the icons
```

Then select **Pixel2000** under System Settings → Colors & Themes → Icons.

## Showcase site

The site lives in `site/` and is deployed by `.github/workflows/pages.yml`.
Preview it locally:

```sh
docker compose up -d
```

Open **http://127.0.0.1:8765/**. This serves `site/` and `Pixel2000/` live;
reload to see edits.
Use `python3 tools/build-site.py` to build the static publication output in
`_site/`, rather than serving that replaceable directory during reviews.

## Contributing

To-do list of app icons: [`docs/APPS-TODO.md`](docs/APPS-TODO.md) (CSV: `docs/apps-todo.csv`). Regenerate it on your PC with `python3 tools/list-missing-apps.py`.

Read [`docs/DESIGN.md`](docs/DESIGN.md) first. It sets the grid, palettes,
lettering rules and the review checklist. Contributed icons must be your own
drawings: don't copy, trace or auto-convert another theme's artwork.

## License

The artwork is licensed under [CC BY-SA 4.0](LICENSE).

App icons are pixel-art interpretations of the apps' own logos. Those names
and logos are trademarks of their owners, and including them here doesn't
mean the owners endorse this project.
