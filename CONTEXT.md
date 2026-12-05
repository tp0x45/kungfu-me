# CONTEXT.md — Project Handoff & GenAI Reproduction Specification

## 1. Project Identity
- **Repository Name:** `kungfu-me`
- **Game Title:** KungFu Montenegro (`KUNGFU MONTENEGRO`)
- **Version:** `0.5.0`
- **Author:** Tomo Popović (2026)
- **Tech Stack:** Python 3.10+, `pygame >= 2.5.0`, `numpy >= 1.24.0`, `pytest >= 7.4.0`
- **Target Platforms:** Cross-platform desktop (Linux Mint 22.x, Windows, macOS), designed for standalone packaging via `PyInstaller`.

## 2. Core Design & Architecture (v0.5.0)
1. **Native 1280×720 HD Resolution:** Renders all four Montenegrin stages, the Montenegrin Referee, the *IK+* bonus round, and 3-tone cel-shaded fighters natively at `1280x720`.
2. **Montenegrin Folk-Costume Referee (`render_referee_hd` in `sprites.py`):** Positioned at arena center-background; tracks fighters with gaze direction and raises his arm with speech callouts (`HAJIME!`, `HALF POINT!`, `FULL POINT!`, `PROMOTED!`, `WINNER!`).
3. **IK+ Ball Deflection Bonus Round (`bonus.py`):** 25-second reflex mode triggered between Montenegro Tour stages (after Stage 1 and Stage 3) and directly selectable from the title menu. Deflects incoming high (green) and low (gold) spheres from left and right using directional standing/crouch guards.
4. **Dynamic Tour Belt Progression (`BELT_RANKS` in `config.py`):** Player 1 advances visually from `WHITE BELT` to `GREEN BELT`, `BROWN BELT`, and `BLACK BELT` across the four Tour stages.
5. **Classic IK 8-Way Controls & 75 ms Diagonal Input Buffer (`fighter.py`):** Player 1 (`Arrows` + `Space`/`Z` Fire + `X` Kick) and Player 2 (`WASD` + `F` Fire + `G` Kick) with `DIAG_PUNCH`, `BACK_KICK`, and buffered front/back somersaults.

## 3. Module Breakdown
- `pyproject.toml`: Configures `pythonpath = ["."]` for direct `pytest -v` execution.
- `config.py`: Native `1280x720` geometry, `BELT_RANKS`, `STAGES`, `TOUR_LADDER`, `DIFFICULTY_LEVELS`, `PALETTE`, and `MOVES`.
- `bonus.py`: `IncomingBall` and `BonusBallChallenge` implementing the *IK+* ball deflection mini-game.
- `sprites.py`: `render_fighter_hd()` (3-tone cel-shaded limbs, lapels, dual belt ends, shockwave rings) and `render_referee_hd()` (Montenegrin folk costume).
- `fighter.py`: `Fighter` FSM with 75 ms jump/flip diagonal buffer, side-switching, guard rules, and belt-scaled AI.
- `renderer.py`: `1280x720` HD backdrop generator, animated stage details, Referee integration, `render_bonus()`, HUD with belt rank display, `[F1]` move guide, and `[F2]` hitbox overlay.
- `audio.py`: Procedural NumPy PCM synthesizer with `[M]` 3-state cycling.
- `main.py`: `KungFuMontenegroGame` orchestrating Tour, Bonus Round, Single Duels, 2P Local Duels, and `headless=True` test mode.
- `generate_docs_assets.py`: Exports all 4 `1280x720` stage screenshots, bonus round screenshot, menu, hitbox diagram, and architecture diagram into `docs/`.
- `tests/test_combat.py`: 9 automated `pytest` tests verifying scoring, referee calls, diagonal punch, buffered somersaults, reverse back kicks, tour belt promotion, bonus ball deflection, and jump physics.
