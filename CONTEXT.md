# CONTEXT.md — Project Handoff & GenAI Reproduction Specification

## 1. Project Identity
- **Repository Name:** `kungfu-me`
- **Game Title:** KungFu Montenegro (`KUNGFU MONTENEGRO`)
- **Version:** `0.4.0`
- **Author:** Tomo Popović (2026)
- **Tech Stack:** Python 3.10+, `pygame >= 2.5.0`, `numpy >= 1.24.0`, `pytest >= 7.4.0`
- **Target Platforms:** Cross-platform desktop (Linux Mint 22.x, Windows, macOS), designed for standalone packaging via `PyInstaller`.

## 2. Core Design & Architecture (v0.4.0)
1. **Native 1280×720 HD Resolution:** Upgraded from `640x360` to native `1280x720` (`BASE_WIDTH = 1280`, `BASE_HEIGHT = 720`) so both the four Montenegrin stages and the articulated fighters render with sharp detail.
2. **Articulated HD 16-Bit Fighters (`sprites.py`):** Uses capsule-based outlined & 3-tone shaded limb kinematics (shoulders, elbows, hands, hips, knees, feet, fluttering headband/belt, and white strike motion-blur crescents) across `WINDUP`, `STRIKE`, and `RECOVER` phases, plus 360° rotation during `FLIP`.
3. **Classic IK 8-Way Controls & 75 ms Diagonal Input Buffer (`fighter.py`):**
   - **Player 1:** `Arrow Keys` + `Space`/`Z` (Fire) + `X` (Kick).
   - **Player 2:** `W/A/S/D` + `F` (Fire) + `G` (Kick).
   - Includes **Rising Diagonal Punch (`Up + Forward + Fire`)**, **Front Somersault (`Up + Forward`)**, **Backflip (`Up + Back`)**, **Reverse Back Kick (`Back + Fire/Kick`)**, and a `75 ms` diagonal input buffer (`JUMP_BUFFER_WINDOW`) so pressing `Up` a few milliseconds before `Left`/`Right` still triggers a somersault.
4. **Four Montenegrin Stages (`STAGES` in `config.py`):** `JADRAN` (Sveti Stefan & Bar), `SKADAR` (Virpazar & Vranjina), `DURMITOR` (Crno Jezero & Bobotov Kuk), and `CITY_KVART` (Podgorica night plaza).

## 3. Module Breakdown
- `pyproject.toml`: Configures `pythonpath = ["."]` for direct `pytest -v` execution.
- `config.py`: Native `1280x720` geometry, `JUMP_BUFFER_WINDOW`, `STAGES`, `TOUR_LADDER`, `DIFFICULTY_LEVELS`, `PALETTE`, and `MOVES` (including `DIAG_PUNCH` and `BACK_KICK`).
- `sprites.py`: `render_fighter_hd()` drawing outlined, shaded articulated fighters, motion arcs, reflections, and rotated somersaults.
- `fighter.py`: `Fighter` FSM with 75 ms jump/flip diagonal buffer, side-switching, guard rules, and belt-scaled AI.
- `renderer.py`: `1280x720` HD backdrop generator, parallax details, HUD, `[F1]` move guide, and `[F2]` hitbox overlay.
- `audio.py`: Procedural NumPy PCM synthesizer with `[M]` 3-state cycling.
- `main.py`: `KungFuMontenegroGame` orchestrating Montenegro Tour, single duels, 2P local duels, `[F1]`/`[F2]` overlays, and `headless=True` test mode.
- `generate_docs_assets.py`: Exports all 4 `1280x720` stage screenshots, menu, hitbox diagram, and architecture diagram into `docs/`.
- `tests/test_combat.py`: 9 automated `pytest` tests verifying scoring, diagonal rising punch, buffered somersault side-switching, reverse back kicks, guard rules, tour progression, and jump physics.
