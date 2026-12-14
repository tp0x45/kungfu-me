#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BUNDLE_SRC="$SCRIPT_DIR/dist/kungfu-me"
ICON_SRC="$SCRIPT_DIR/docs/kungfu-me-icon.png"

if [ ! -f "$BUNDLE_SRC/kungfu-me" ]; then
    echo "Bundle not found at $BUNDLE_SRC. Running ./build.sh first..."
    bash "$SCRIPT_DIR/build.sh"
fi

BIN_DIR="$HOME/.local/bin"
OPT_DIR="$HOME/.local/share/kungfu-me/app"
ICON_DIR="$HOME/.local/share/icons/hicolor/256x256/apps"
APP_DIR="$HOME/.local/share/applications"

mkdir -p "$BIN_DIR" "$(dirname "$OPT_DIR")" "$ICON_DIR" "$APP_DIR"

rm -rf "$OPT_DIR"
cp -r "$BUNDLE_SRC" "$OPT_DIR"
chmod +x "$OPT_DIR/kungfu-me"
ln -sf "$OPT_DIR/kungfu-me" "$BIN_DIR/kungfu-me"

if [ -f "$ICON_SRC" ]; then
    cp "$ICON_SRC" "$ICON_DIR/kungfu-me.png"
elif [ -f "$SCRIPT_DIR/assets/icon.png" ]; then
    cp "$SCRIPT_DIR/assets/icon.png" "$ICON_DIR/kungfu-me.png"
fi

cat > "$APP_DIR/kungfu-me.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=KungFu Montenegro
GenericName=16-Bit Retro Arcade Martial Arts Duel
Comment=Martial arts duel across 8 Montenegrin arenas
Exec=$BIN_DIR/kungfu-me
Icon=$ICON_DIR/kungfu-me.png
Terminal=false
Categories=Game;ArcadeGame;
Keywords=karate;kungfu;arcade;retro;montenegro;
StartupWMClass=kungfu-me
EOF

chmod +x "$APP_DIR/kungfu-me.desktop"
if command -v gtk-update-icon-cache >/dev/null 2>&1; then
    gtk-update-icon-cache -f -t "$HOME/.local/share/icons/hicolor" || true
fi
if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database "$APP_DIR" || true
fi

echo "==> Installed kungfu-me to $OPT_DIR and linked $BIN_DIR/kungfu-me"
echo "==> Desktop launcher created at $APP_DIR/kungfu-me.desktop"
