#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

if [ -d ".venv" ]; then
    source .venv/bin/activate
fi

echo "==> Running pytest suite..."
pytest -v

echo "==> Generating HD screenshots, desktop icon, pre-baked sprite cache, and diagrams..."
python3 generate_docs_assets.py

echo "==> Building fast-start Linux bundle with PyInstaller (--onedir)..."
pyinstaller --noconfirm --clean --onedir --windowed \
    --name kungfu-me \
    --icon=assets/icon.png \
    --add-data "assets:assets" \
    main.py

echo "==> Build complete: $SCRIPT_DIR/dist/kungfu-me/kungfu-me"
