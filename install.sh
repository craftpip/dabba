#!/bin/sh
# Install the dabba suite for the current user: icons, Plasma style,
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
LINK=0 APPLY=0 UNINSTALL=0 SCHEME=dabba
for arg in "$@"; do
    case "$arg" in
        --link) LINK=1 ;;
        --apply) APPLY=1 ;;
        --light) SCHEME=dabba-light ;;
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

PARTS="icons/dabba plasma/desktoptheme/dabba aurorae/themes/dabba color-schemes/dabba.colors color-schemes/dabba-light.colors plasma/look-and-feel/org.dabba.desktop plasma/look-and-feel/org.dabba.light.desktop"
if [ "$UNINSTALL" = 1 ]; then
    echo "Removing dabba:"
    for part in $PARTS; do
        if [ -e "$DATA/$part" ] || [ -L "$DATA/$part" ]; then rm -rf "$DATA/$part"; echo "  $DATA/$part"; fi
    done
    rm -f "$HOME/.cache/icon-cache.kcache"
    echo "Done. If Plasma was still using it, pick other themes in System Settings > Colors & Themes."
    exit 0
fi

echo "Installing dabba:"
put "$HERE/dabba" "$DATA/icons/dabba"
put "$HERE/plasma/desktoptheme/dabba" "$DATA/plasma/desktoptheme/dabba"
put "$HERE/aurorae/themes/dabba" "$DATA/aurorae/themes/dabba"
put "$HERE/color-schemes/dabba.colors" "$DATA/color-schemes/dabba.colors"
put "$HERE/color-schemes/dabba-light.colors" "$DATA/color-schemes/dabba-light.colors"
put "$HERE/plasma/look-and-feel/org.dabba.desktop" "$DATA/plasma/look-and-feel/org.dabba.desktop"
put "$HERE/plasma/look-and-feel/org.dabba.light.desktop" "$DATA/plasma/look-and-feel/org.dabba.light.desktop"

# GTK icon cache for a copied install (a linked one would write it into this checkout).
if [ "$LINK" = 0 ] && command -v gtk-update-icon-cache >/dev/null; then
    gtk-update-icon-cache -qf "$DATA/icons/dabba" 2>/dev/null || true
fi
rm -f "$HOME/.cache/icon-cache.kcache"

if [ "$APPLY" = 1 ]; then
    echo "Applying it to KDE Plasma:"
    for tool in /usr/lib/*/libexec/plasma-changeicons /usr/libexec/plasma-changeicons /usr/lib/libexec/plasma-changeicons; do
        [ -x "$tool" ] && { "$tool" dabba; break; }
    done
    plasma-apply-desktoptheme dabba
    plasma-apply-colorscheme "$SCHEME"
    kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key library org.kde.kwin.aurorae
    kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key theme __aurorae__svg__dabba
    qdbus6 org.kde.KWin /KWin reconfigure >/dev/null 2>&1 || true
    echo "Done."
else
    echo
    echo "In System Settings > Colors & Themes > Global Theme, pick dabba"
    echo "or dabba light to switch everything at once. Or pick each part:"
    echo "  Icons: dabba   Plasma Style: dabba"
    echo "  Window Decorations: dabba   Colors: dabba or dabba light"
    echo "Or run ./install.sh --apply to switch everything at once."
fi
