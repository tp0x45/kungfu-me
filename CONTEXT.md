# CONTEXT.md — Project Handoff & GenAI Reproduction Specification

## 1. Project Identity
- **Repository Name:** `kungfu-me`
- **Game Title:** KungFu Montenegro (`KUNGFU MONTENEGRO`)
- **Version:** `0.3.0`
- **Author:** Tomo Popović (2026)
- **Tech Stack:** Python 3.10+, `pygame >= 2.5.0`, `numpy >= 1.24.0`, `pytest >= 7.4.0`
- **Target Platforms:** Cross-platform desktop (Linux Mint 22.x, Windows, macOS), designed for standalone packaging via `PyInstaller`.

## 2. Core Design & Cultural Theme
1. **Classic IK Controls & Acrobatics:**
   - **Player 1:** `Arrow Keys` + `Space`/`Z` (Fire — 8-way IK attacks) + `X` (Kick shortcut).
   - **Player 2:** `W/A/S/D` + `F` (Fire — 8-way IK attacks) + `G` (Kick shortcut).
   - Fighters can walk past each other or execute **Front Somersaults (`Up + Forward`)** and **Backflips (`Up + Back`)** to switch sides, and strike behind themselves with **Reverse Back Kicks (`Back + Fire/Kick`)**.
2. **Crisp 16-Bit Pixel-Art Sprites (`sprites.py`):** Hand-crafted 2x pixel-art grids with dark outlines, shading, stripes, belts, and smooth 360° somersault rotation.
3. **Four Montenegrin Stages (`STAGES` in `config.py`):** `JADRAN` (Sveti Stefan & Bar), `SKADAR` (Virpazar & Vranjina), `DURMITOR` (Crno Jezero & Bobotov Kuk), and `CITY_KVART` (Podgorica night plaza).
4. **Zero External Assets:** All visuals and 7/8 Balkan-pentatonic NumPy PCM audio are generated in memory.

## 3. Module Breakdown
- `pyproject.toml`: Configures `pythonpath = ["."]` so `pytest -v` works directly from root.
- `config.py`: Constants, `STAGES`, `TOUR_LADDER`, `DIFFICULTY_LEVELS`, `PALETTE`, and `MOVES` (including `reverse` flag for back kicks).
- `sprites.py`: `SpriteSheetBank` generating 2x outlined pixel-art surfaces and rotated somersault frames.
- `fighter.py`: `Fighter` FSM supporting somersaults (`FLIP`), side-switching, neutral/retreat high guard, crouch low guard, and belt-scaled AI.
- `renderer.py`: Offscreen `640x360` renderer with parallax Montenegrin backdrops, sprite floor reflections, spark/dust particles, and `[F1]` control guide.
- `audio.py`: Procedural NumPy PCM synthesizer with `[M]` 3-state cycling.
- `main.py`: `KungFuMontenegroGame` orchestrating Montenegro Tour, single duels, 2P local duels, and `headless=True` test mode.
- `generate_docs_assets.py`: Exports all 4 stage screenshots, menu, hitbox diagram, and architecture diagram into `docs/`.
- `tests/test_combat.py`: 8 automated `pytest` tests verifying scoring, guard rules, front somersault side-switching, reverse back kicks, tour progression, and jump physics.
