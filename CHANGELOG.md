# Changelog — KungFu Montenegro (`kungfu-me`)

## [0.9.10] - 2026-12-06
### Added
- **4 New Montenegrin Arenas (`config.py`, `renderer.py`):** Added `KOTOR` (Boka Kotorska), `ULCINJ` (Old Town & Ada Bojana), `LOVCEN` (Lovćen & Cetinje), and `PROKLETIJE` (Prokletije & Komovi) with custom procedural backdrops and `assets/stages/` support.
- **Diverse Opponents & P1 Character Selection (`config.py`, `fighter.py`, `sprites.py`, `main.py`, `renderer.py`):** Added `[G]` fighter toggle (`LEE [M]` / `JELENA [F]`), 5th outfit (`CRIMSON MONTENEGRO`), multi-tint hair recoloring (`black`, `auburn`, `chestnut`, `silver`), subtle `body_scale`, and unique Tour/Single rival profiles with AI style modifiers.
- **Practice Overlay Fix & Tests (`practice.py`, `tests/test_combat.py`):** Widened the Practice HUD panel to `880px` with automatic text wrapping and separate key-hint line, plus 4 new unit tests.

## [0.9.9] - 2026-12-06
### Added
- Wired interactive `PRACTICE` mode into `main.py` and `renderer.py`, plus alpha-safe `.sprite_cache/` disk caching in `sprites.py`.
