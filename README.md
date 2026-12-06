# Pixel2000

A chunky, hand-drawn pixel-art suite for **KDE Plasma 6**: icons, a Plasma
style, a window decoration, colour schemes and a Global Theme that ties them
together, so the whole desktop becomes one pixelated piece. It's inspired by the 2000-era desktop, Windows XP and
Minecraft's blocky look.

Everything is drawn on the pixel grid with solid colours, stepped corners and
hard edges. Nothing is blurred, traced or auto-converted.

**See it live:** https://craftpip.github.io/pixel2000/ shows real screenshots
of every part, an icon gallery and the downloads. Its
[live demo](https://craftpip.github.io/pixel2000/desktop/) is a Plasma desktop
in the browser, wearing the suite.

## What's in the suite

| Part | Folder | What it covers |
|---|---|---|
| **Icons** | `Pixel2000/` | 4,000+ drawings and 4,000+ aliases: apps, folders, file types, drives, toolbar actions, System Settings pages, Plasma widgets, emblems, emoji and flat white tray indicators |
| **Plasma style** | `plasma/desktoptheme/pixel2000/` | A floating pill-shaped panel, the launcher and tray popups with stepped corners, tooltips, task manager states, buttons, fields, sliders and switches |
| **Window decoration** | `aurorae/themes/Pixel2000/` | An Aurorae frame for KWin: black pixel outline with cut corners, a navy-to-blue title bar and flat 3 × 3-pixel title buttons |
| **Colour schemes** | `color-schemes/` | **Pixel 2000** (dark greys with a blue accent) and **Pixel 2000 Light** (the classic grey) |
| **Global Themes** | `plasma/look-and-feel/` | **Pixel2000** and **Pixel2000 Light**: switch all four parts at once, with an optional floating pill panel layout |

### Icons

Icons are drawn on a 32 × 32 grid, and tray glyphs on 22 × 22. File types
carry hand-drawn pixel lettering, checked at 24 and 32 px. Tray indicators and
`-symbolic` icons follow the panel's text colour, so they work on light and
dark panels. Icons the set doesn't have yet fall back to `hicolor`; to fill
gaps from another theme, add it to the `Inherits=` line in
`Pixel2000/index.theme`. The icons also work on GNOME, XFCE, Cinnamon, MATE
and LXQt.

### Plasma style, window decoration and colours

The Plasma style, the window decoration and the colour schemes share the
icons' 4 px art pixel, black outline and blue accent `#1084d0`. The Plasma
style stays dark under either colour scheme. The colour schemes paint
window contents and match the decoration's title bar.

## Install

### Pick parts one by one

Every part is its own download on the
[latest release](https://github.com/craftpip/pixel2000/releases/latest).
Download it, open the System Settings page below, and click
**Install from File…**:

| Download | System Settings page |
|---|---|
| `pixel2000-icons.tar.gz` | Colors & Themes → Icons |
| `pixel2000-plasma-style.tar.gz` | Colors & Themes → Plasma Style |
| `pixel2000-window-decoration.tar.gz` | Colors & Themes → Window Decorations |
| `Pixel2000.colors`, `Pixel2000Light.colors` | Colors & Themes → Colors |
| `pixel2000-global-theme.tar.gz`, `pixel2000-light-global-theme.tar.gz` | Colors & Themes → Global Theme |

For the whole feel, install the four parts and then a Global Theme. Picking
the Global Theme switches them all together. Tick *Use desktop layout from
theme* to get the floating pill panel as well.

### Everything with one command

```sh
git clone https://github.com/craftpip/pixel2000.git
cd pixel2000
./install.sh --apply    # installs every part and switches Plasma to it
```

Or download `pixel2000-suite.tar.gz` from the release, extract it and run the
same command inside the `pixel2000` folder.

- `./install.sh` without `--apply` only installs. Pick the Global Theme or each
  part in **System Settings → Colors & Themes** afterwards.
- `--light` applies Pixel 2000 Light instead of the dark scheme.
- `--link` symlinks instead of copying, so edits in this checkout show up on
  the desktop straight away.
- `--uninstall` removes everything the script installed.

### Building the packages

`python3 tools/build-packages.py` writes every download into `dist/`. Add
`--previews` to redraw the Global Theme preview pictures from the running dev
site. Pushing a tag such as `v1.0` publishes the packages as a GitHub release
through `.github/workflows/release.yml`.

## Showcase site

The site lives in `site/` and is deployed by `.github/workflows/pages.yml`.
Preview it locally:

```sh
docker compose up -d
```

Open **http://127.0.0.1:8765/**. This serves `site/` and `Pixel2000/` live;
reload to see edits. The homepage is `site/index.html`, with screenshots in
`site/shots/`. The live desktop demo and icon explorer is `site/desktop/`, at
**http://127.0.0.1:8765/desktop/**.
Use `python3 tools/build-site.py` to build the static publication output in
`_site/`, rather than serving that replaceable directory during reviews.
The site's panel and window frame pieces are drawn by
`python3 tools/site-chrome.py`.

## Contributing

To-do list of app icons: [`docs/APPS-TODO.md`](docs/APPS-TODO.md) (CSV: `docs/apps-todo.csv`). Regenerate it on your PC with `python3 tools/list-missing-apps.py`.

Read [`docs/DESIGN.md`](docs/DESIGN.md) first. It sets the grid, palettes,
lettering rules and the review checklist. Contributed artwork must be your own
drawing: don't copy, trace or auto-convert another theme's artwork.

## License

- Icons, colour schemes and Global Themes: [CC BY-SA 4.0](LICENSE).
- Plasma style: LGPL, as it builds on the Breeze Plasma theme by the KDE
  Visual Design Group.
- Window decoration: GPL-3.0.

App icons are pixel-art interpretations of the apps' own logos. Those names
and logos are trademarks of their owners, and including them here doesn't
mean the owners endorse this project.
