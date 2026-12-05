#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

if [ -d ".venv" ]; then
    source .venv/bin/activate
fi

echo "==> Running pytest suite..."
pytest -v

echo "==> Generating HD screenshots, icon, and conceptual diagrams..."
python3 generate_docs_assets.py

echo "==> Building standalone Linux binary with PyInstaller (bundling assets/)..."
pyinstaller --noconfirm --clean --onefile --windowed \
    --name kungfu-me \
    --add-data "assets:assets" \
    main.py

echo "==> Build complete: $SCRIPT_DIR/dist/kungfu-me"
