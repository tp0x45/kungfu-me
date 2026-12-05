# Changelog — KungFu Montenegro (`kungfu-me`)

All notable changes to this project will be documented in this file.

## [0.3.0] - 2026-12-05
### Added
- Crisp 2x outlined and shaded 16-bit pixel-art fighter sprites (`sprites.py`) replacing primitive stick geometry.
- Classic C64 *International Karate* acrobatics: Front Somersault (`Up + Forward`) to vault over opponents and switch sides, and Backflip (`Up + Backward`).
- Reverse Back Kick (`Backward + Fire/Kick`) to strike opponents positioned behind the fighter.
- `pyproject.toml` so `pytest -v` executes directly from the repository root without extra `PYTHONPATH` flags.

### Changed
- Reassigned Player 1 primary controls to `Arrow Keys` + `Space`/`Z` (Fire) & `X` (Kick), and Player 2 local controls to `W/A/S/D` + `F` (Fire) & `G` (Kick).
- Removed solid horizontal collision blocking so fighters can freely pass each other and switch sides.

## [0.2.0] - 2026-12-05
### Added
- Four authentic Montenegrin stages: Jadran Coast (Sveti Stefan & Bar), Skadar Lake (Virpazar & Vranjina), Durmitor (Crno Jezero & Bobotov Kuk), and Podgorica City Kvart Night.
- `1P Montenegro Tour` sequential ladder mode across all four stages and live `[B]` arena switching.
- 7/8 Balkan-pentatonic procedural NumPy groove loop and `generate_docs_assets.py`.

## [0.1.0] - 2026-12-05
### Added
- Initial playable prototype (`Jade Fist`) with point-based combat (`0.5` / `1.0` points, first to `3.0`), procedural NumPy sound effects, and `pytest` combat suite.
