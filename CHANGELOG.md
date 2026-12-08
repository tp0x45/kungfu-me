# Changelog — KungFu Montenegro (`kungfu-me`)

## [1.1.0] - 2026-12-08
### Added
- **Immediate Startup Splash Screen (`main.py`, `renderer.py`):** Renders `assets/splash.png` with a live loading progress bar immediately upon window creation while sprites and stage backdrops initialize.
- **Writable User Cache on Linux (`sprites.py`):** Falls back automatically to `~/.cache/kungfu-me/` when the application directory is read-only (e.g., system desktop installs or PyInstaller bundles).
- **Looping 8-Stage Tour Cycles & Belt Progression (`config.py`, `main.py`, `fighter.py`):** Completing all 8 Montenegrin stages promotes the player's belt rank (`WHITE` -> `YELLOW` -> `GREEN` -> `BLUE` -> `PURPLE` -> `BROWN` -> `RED` -> `BLACK BELT` -> `DAN`) and begins the next cycle with faster, tougher AI rivals.
- **Persistent High Scores (`scores.py`, `renderer.py`):** Tracks arcade run points and saves `best_points`, `best_cycle`, and `best_belt` to `~/.local/share/kungfu-me/highscores.json`.

## [1.0.0] - 2026-12-06
### Added
- Dedicated female fighter sprite bank (`fighter_f1.png`), 8-stage Montenegro Tour, and release documentation split.
