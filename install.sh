#!/bin/sh
# Install Pixel2000 for the current user. Run with --link to symlink instead
# of copying, so edits in this checkout show up on the desktop directly.
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
DEST="${XDG_DATA_HOME:-$HOME/.local/share}/icons/Pixel2000"
mkdir -p "$(dirname "$DEST")"
rm -rf "$DEST"
if [ "${1:-}" = "--link" ]; then
    ln -s "$HERE/Pixel2000" "$DEST"
else
    cp -r "$HERE/Pixel2000" "$DEST"
fi
command -v gtk-update-icon-cache >/dev/null && gtk-update-icon-cache -qf "$DEST" 2>/dev/null || true
rm -f "$HOME/.cache/icon-cache.kcache"
echo "Installed to $DEST"
echo "Select it in System Settings > Colors & Themes > Icons, or run:"
echo "  /usr/lib/x86_64-linux-gnu/libexec/plasma-changeicons Pixel2000"
