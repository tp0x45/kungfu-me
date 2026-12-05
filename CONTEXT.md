# CONTEXT.md — Project Handoff, Architecture & GenAI Reproduction Specification

## 1. Project Identity
- **Repository Name:** `kungfu-me`
- **Game Title:** KungFu Montenegro (`KUNGFU MONTENEGRO`)
- **Version:** `0.6.0`
- **Author:** Tomo Popović (2026)
- **Tech Stack:** Python 3.10+, `pygame >= 2.5.0`, `numpy >= 1.24.0`, `pytest >= 7.4.0`, `pyinstaller >= 6.0.0`
- **Target Platforms:** Cross-platform desktop (Linux Mint 22.x primary with `build.sh` and `install_desktop.sh`, Windows, macOS).

## 2. Core Design & Architecture (v0.6.0)
1. **Zero-Asset Procedural Pipeline:** All 1280×720 HD backdrops, tapered 4-tone cel-shaded fighters, Montenegrin folk-costume Referee, app icon (`docs/kungfu-me-icon.png`), conceptual diagrams, and FM/Karplus-Strong audio waveforms are generated in code with zero external media files.
2. **Articulated Anatomical Fighters (`sprites.py`):** Uses `_draw_tapered_limb()` (tapered thigh/calf and upper-arm/forearm geometry with 4-tone cel-shading), `_draw_sculpted_head()` (jawline, nose, brow, eye, headband), `_draw_shoe()`, gi folds, dual belt ends, and 3-phase strike kinematics (`WINDUP`, `STRIKE` + white motion arcs/shockwaves, `RECOVER`).
3. **Enriched 1280×720 Montenegrin Stages (`renderer.py`):** `JADRAN` (Sveti Stefan & Bar with sea reflections, sailboat, lighthouse, seagulls), `SKADAR` (Virpazar & Vranjina with island reflections, stone arches, reeds, lilies, *čun*), `DURMITOR` (Crno Jezero & Bobotov Kuk with glacial reflections, mountain lodge, pine shore), and `CITY_KVART` (Podgorica night plaza with glass storefronts, neon signs, streetlamps, boulevard lights).
4. **Richer Procedural Audio (`audio.py`):** Combines FM metallic bronze gong, dual-formant *kiai* shouts, sub-bass + foley body impacts, and a 7/8 Balkan-pentatonic groove pairing triangle bass, Karplus-Strong plucked lead (`_pluck_note`), and *tapan* drum accents.
5. **Linux Packaging (`build.sh` & `install_desktop.sh`):** Builds a single-file binary `dist/kungfu-me` via `PyInstaller` and installs it to `~/.local/bin/kungfu-me` with a `256x256` icon and `.desktop` launcher.

## 3. Module & Script Map
- `pyproject.toml`: Configures `pythonpath = ["."]` for direct `pytest -v` execution.
- `config.py`: Native `1280x720` geometry, `BELT_RANKS`, `STAGES`, `TOUR_LADDER`, `DIFFICULTY_LEVELS`, `PALETTE`, and `MOVES`.
- `bonus.py`: `IncomingBall` and `BonusBallChallenge` implementing the *IK+* ball deflection mini-game.
- `sprites.py`: `render_fighter_hd()` and `render_referee_hd()`.
- `fighter.py`: `Fighter` FSM with 75 ms jump/flip diagonal buffer, side-switching, guard rules, and belt-scaled AI.
- `renderer.py`: `1280x720` HD backdrop generator, water reflections, Referee integration, `render_bonus()`, HUD with belt rank display, `[F1]` move guide, and `[F2]` hitbox overlay.
- `audio.py`: Procedural NumPy FM + Karplus-Strong synthesizer with `[M]` 3-state cycling.
- `main.py`: `KungFuMontenegroGame` orchestrating Tour, Bonus Round, Single Duels, 2P Local Duels, and `headless=True` test mode.
- `generate_docs_assets.py`: Exports all 4 `1280x720` stage screenshots, bonus round screenshot, menu, hitbox diagram, conceptual combat diagram (`docs/conceptual_combat_diagram.png`), architecture diagram (`docs/architecture_diagram.png`), and `256x256` app icon (`docs/kungfu-me-icon.png`).
- `build.sh` & `install_desktop.sh`: Automated `PyInstaller` build and Linux Mint `.desktop` installer.
- `tests/test_combat.py`: 9 automated `pytest` tests covering combat, referee calls, diagonal punch, buffered somersaults, reverse back kicks, tour belt promotion, bonus ball deflection, and jump physics.
