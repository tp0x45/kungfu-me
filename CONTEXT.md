# CONTEXT.md — Project Handoff, Architecture & GenAI Reproduction Specification

## 1. Project Identity
- **Repository Name:** `kungfu-me`
- **Game Title:** KungFu Montenegro (`KUNGFU MONTENEGRO`)
- **Version:** `0.8.0`
- **Author:** Tomo Popović (2026)
- **Tech Stack:** Python 3.10+, `pygame >= 2.5.0`, `numpy >= 1.24.0`, `pytest >= 7.4.0`, `pyinstaller >= 6.0.0`
- **Target Platforms:** Cross-platform desktop (Linux Mint 22.x primary with `build.sh` and `install_desktop.sh`, Windows, macOS).

## 2. Core Design & Architecture (v0.8.0)
1. **16-Bit Neo-Geo Scenic Backdrop Loader (`renderer.py` + `assets/stages/`):** Loads high-resolution 16-bit pixel-art landscapes (`stage_1_jadran`, `stage_2_skadar`, `stage_3_durmitor`, `stage_4_city_kvart` in `.png`/`.jpg`/`.jpeg`), scales them to `1360x720` for smooth horizontal camera parallax (`PARALLAX_PAD = 80`), and falls back seamlessly to procedural backdrops when files are absent.
2. **Realistic 1:7 Proportional HD Fighters (`sprites.py`):** Renders ~185px-tall martial artists with realistic head-to-body ratio, neck, pectoral/core shading, tapered deltoid/forearm and thigh/calf musculature, detailed footwear, 3-phase strike kinematics, and a Montenegrin folk-costume Referee.
3. **PyInstaller Resource Bundling (`config.py`, `build.sh`):** `resource_path()` resolves `sys._MEIPASS` when frozen, and `build.sh` bundles `assets/` via `--add-data "assets:assets"`.
4. **USB / Bluetooth Gamepad Support (`gamepad.py`), Simultaneous Strike Clash (`main.py`), and Selectable Outfits (`[C]`):** Full hot-plug controller support, mid-air strike parries (`CLASH!`), and 4 martial-arts color palettes.

## 3. Module & Script Map
- `pyproject.toml`: Configures `pythonpath = ["."]` for direct `pytest -v` execution.
- `config.py`: `resource_path()`, native `1280x720` geometry (`FLOOR_Y = 626`), `FIGHTER_OUTFITS`, `BELT_RANKS`, `STAGES` (with `asset_stem`), `TOUR_LADDER`, `DIFFICULTY_LEVELS`, `PALETTE`, and `MOVES`.
- `renderer.py`: `_load_or_build_stage_backdrop()` loading `assets/stages/<asset_stem>.(png|jpg|jpeg)`, horizontal parallax pan, Referee integration, `render_bonus()`, HUD, `[F1]` guide, and `[F2]` hitbox overlay.
- `sprites.py`: `render_fighter_hd()` (realistic 1:7 proportions) and `render_referee_hd()`.
- `fighter.py`: `Fighter` FSM with 75 ms jump/flip diagonal buffer, side-switching, guard rules, and belt-scaled AI.
- `gamepad.py`: `GamepadManager` handling hot-plug joysticks for 1P and 2P.
- `bonus.py`: `IncomingBall` and `BonusBallChallenge` implementing the *IK+* ball deflection mini-game.
- `audio.py`: Procedural NumPy FM + Karplus-Strong synthesizer with `clash` chime and 3-state `[M]` cycling.
- `main.py`: `KungFuMontenegroGame` orchestrating Tour, Bonus Round, Strike Clashes, Single Duels, 2P Local Duels, and `headless=True` test mode.
- `generate_docs_assets.py`: Exports all 4 `1280x720` stage screenshots (using `assets/stages/` if present), bonus round screenshot, menu, hitbox diagram, conceptual combat diagram, architecture diagram, and `256x256` app icon into `docs/`.
- `build.sh` & `install_desktop.sh`: Automated `PyInstaller` build (bundling `assets/`) and Linux Mint `.desktop` installer.
- `tests/test_combat.py`: 12 automated `pytest` tests covering combat, strike clashes, outfit cycling, gamepad polling, referee calls, diagonal punch, buffered somersaults, reverse back kicks, tour belt promotion, bonus ball deflection, and jump physics.
