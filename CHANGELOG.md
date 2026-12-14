# Changelog — KungFu Montenegro (`kungfu-me`)

## [1.1.1] - 2026-12-14
### Improved
- **Fast Installed Startup (`sprites.py`, `renderer.py`, `build.sh`, `install_desktop.sh`):** Pre-bakes sliced sprite poses into `assets/sprite_cache/` during build, loads stage backdrops lazily on demand instead of decoding all 8 arenas at boot, and switches PyInstaller packaging to `--onedir` to eliminate `/tmp` archive unpacking delays on Linux Mint.
- **Desktop & Window Icon (`generate_docs_assets.py`, `main.py`, `install_desktop.sh`):** Generates 256x256 PNG icon (`docs/kungfu-me-icon.png` and `assets/icon.png`), applies it to the Pygame window titlebar, and updates the Linux Mint icon cache.
- **Neutral Naming & Repository Hygiene (`config.py`, `main.py`, `renderer.py`, `.gitignore`):** Removes third-party game references (`arcade` / `16-bit retro`) across menus and documentation and adds a clean `.gitignore` excluding build/cache artifacts.

## [1.1.0] - 2026-12-08
### Added
- Immediate startup splash screen (`assets/splash.png`), writable user cache (`~/.cache/kungfu-me/`), looping 8-stage Tour cycles with belt promotions, and persistent JSON high scores (`~/.local/share/kungfu-me/highscores.json`).

## [1.0.0] - 2026-12-06
### Added
- Dedicated female fighter sprite bank (`fighter_f1.png`), 8-stage Montenegro Tour, and release documentation split.
