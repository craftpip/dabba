#!/bin/sh
# Install the Pixel2000 suite for the current user: icons, Plasma style,
# window decoration, colour schemes and the two Global Themes.
#
#   ./install.sh            copy everything into ~/.local/share
#   ./install.sh --link     symlink instead, so edits in this checkout show up
#                           on the desktop directly
#   ./install.sh --apply    also switch KDE Plasma to the whole suite
#                           (dark colour scheme; add --light for the light one)
#   ./install.sh --uninstall  remove everything this script installed
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
LINK=0 APPLY=0 UNINSTALL=0 SCHEME=Pixel2000
for arg in "$@"; do
    case "$arg" in
        --link) LINK=1 ;;
        --apply) APPLY=1 ;;
        --light) SCHEME=Pixel2000Light ;;
        --uninstall) UNINSTALL=1 ;;
        -h|--help) sed -n '2,10p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
        *) echo "Unknown option: $arg" >&2; exit 2 ;;
    esac
done

# put SOURCE DEST: copy or link one file or folder, replacing what was there.
put() {
    mkdir -p "$(dirname "$2")"
    rm -rf "$2"
    if [ "$LINK" = 1 ]; then ln -s "$1" "$2"; else cp -r "$1" "$2"; fi
    echo "  $2"
}

PARTS="icons/Pixel2000 plasma/desktoptheme/pixel2000 aurorae/themes/Pixel2000 color-schemes/Pixel2000.colors color-schemes/Pixel2000Light.colors plasma/look-and-feel/org.pixel2000.desktop plasma/look-and-feel/org.pixel2000.light.desktop"
if [ "$UNINSTALL" = 1 ]; then
    echo "Removing Pixel2000:"
    for part in $PARTS; do
        if [ -e "$DATA/$part" ] || [ -L "$DATA/$part" ]; then rm -rf "$DATA/$part"; echo "  $DATA/$part"; fi
    done
    rm -f "$HOME/.cache/icon-cache.kcache"
    echo "Done. If Plasma was still using it, pick other themes in System Settings > Colors & Themes."
    exit 0
fi

echo "Installing Pixel2000:"
put "$HERE/Pixel2000" "$DATA/icons/Pixel2000"
put "$HERE/plasma/desktoptheme/pixel2000" "$DATA/plasma/desktoptheme/pixel2000"
put "$HERE/aurorae/themes/Pixel2000" "$DATA/aurorae/themes/Pixel2000"
put "$HERE/color-schemes/Pixel2000.colors" "$DATA/color-schemes/Pixel2000.colors"
put "$HERE/color-schemes/Pixel2000Light.colors" "$DATA/color-schemes/Pixel2000Light.colors"
put "$HERE/plasma/look-and-feel/org.pixel2000.desktop" "$DATA/plasma/look-and-feel/org.pixel2000.desktop"
put "$HERE/plasma/look-and-feel/org.pixel2000.light.desktop" "$DATA/plasma/look-and-feel/org.pixel2000.light.desktop"

# GTK icon cache for a copied install (a linked one would write it into this checkout).
if [ "$LINK" = 0 ] && command -v gtk-update-icon-cache >/dev/null; then
    gtk-update-icon-cache -qf "$DATA/icons/Pixel2000" 2>/dev/null || true
fi
rm -f "$HOME/.cache/icon-cache.kcache"

if [ "$APPLY" = 1 ]; then
    echo "Applying it to KDE Plasma:"
    for tool in /usr/lib/*/libexec/plasma-changeicons /usr/libexec/plasma-changeicons /usr/lib/libexec/plasma-changeicons; do
        [ -x "$tool" ] && { "$tool" Pixel2000; break; }
    done
    plasma-apply-desktoptheme pixel2000
    plasma-apply-colorscheme "$SCHEME"
    kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key library org.kde.kwin.aurorae
    kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key theme __aurorae__svg__Pixel2000
    qdbus6 org.kde.KWin /KWin reconfigure >/dev/null 2>&1 || true
    echo "Done."
else
    echo
    echo "In System Settings > Colors & Themes > Global Theme, pick Pixel2000"
    echo "or Pixel2000 Light to switch everything at once. Or pick each part:"
    echo "  Icons: Pixel2000   Plasma Style: Pixel2000"
    echo "  Window Decorations: Pixel 2000   Colors: Pixel 2000 or Pixel 2000 Light"
    echo "Or run ./install.sh --apply to switch everything at once."
fi
