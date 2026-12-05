# CONTEXT.md — Project Handoff, Architecture & GenAI Reproduction Specification

## 1. Project Identity
- **Repository Name:** `kungfu-me`
- **Game Title:** KungFu Montenegro (`KUNGFU MONTENEGRO`)
- **Version:** `0.7.0`
- **Author:** Tomo Popović (2026)
- **Tech Stack:** Python 3.10+, `pygame >= 2.5.0`, `numpy >= 1.24.0`, `pytest >= 7.4.0`, `pyinstaller >= 6.0.0`
- **Target Platforms:** Cross-platform desktop (Linux Mint 22.x primary with `build.sh` and `install_desktop.sh`, Windows, macOS).

## 2. Core Design & Architecture (v0.7.0)
1. **Zero-Asset Procedural Pipeline:** All 1280×720 HD backdrops, tapered 4-tone cel-shaded fighters, Montenegrin folk-costume Referee, app icon (`docs/kungfu-me-icon.png`), conceptual diagrams, and FM/Karplus-Strong audio waveforms are generated in code with zero external media files.
2. **USB / Bluetooth Gamepad Support (`gamepad.py`):** `GamepadManager` detects hot-plugged controllers (`JOYDEVICEADDED` / `JOYDEVICEREMOVED`) and merges D-pad/analog-stick + button inputs seamlessly with keyboard bindings for Player 1 and Player 2.
3. **Simultaneous Strike Clash (`resolve_combat` in `main.py`):** Checks `hb1.colliderect(hb2)` before hurtbox resolution; simultaneous active strikes trigger a mutual parry (`BLOCK` state, recoil impulse, `clash` sound, sparks, and `CLASH!` banner) with zero points awarded.
4. **Selectable Fighter Outfits (`FIGHTER_OUTFITS` in `config.py`):** Players can press `[C]` on the title screen to cycle between `DRAGON YELLOW`, `CLASSIC WHITE GI`, `ADRIATIC BLUE GI`, and `SHADOW BLACK`.
5. **Articulated Anatomical Fighters & Enriched Arenas (`sprites.py`, `renderer.py`):** Tapered limb geometry, 4-tone cel-shading, gi folds, sculpted facial profile, mountain water reflections across all four Montenegrin stages, and Montenegrin folk-costume Referee.

## 3. Module & Script Map
- `pyproject.toml`: Configures `pythonpath = ["."]` for direct `pytest -v` execution.
- `config.py`: Native `1280x720` geometry, `FIGHTER_OUTFITS`, `BELT_RANKS`, `STAGES`, `TOUR_LADDER`, `DIFFICULTY_LEVELS`, `PALETTE`, and `MOVES`.
- `gamepad.py`: `GamepadManager` handling hot-plug joysticks for 1P and 2P.
- `bonus.py`: `IncomingBall` and `BonusBallChallenge` implementing the *IK+* ball deflection mini-game.
- `sprites.py`: `render_fighter_hd()` and `render_referee_hd()`.
- `fighter.py`: `Fighter` FSM with 75 ms jump/flip diagonal buffer, side-switching, guard rules, and belt-scaled AI.
- `renderer.py`: `1280x720` HD backdrop generator, water reflections, Referee integration, `render_bonus()`, HUD, `[F1]` guide, and `[F2]` hitbox overlay.
- `audio.py`: Procedural NumPy FM + Karplus-Strong synthesizer with `clash` chime and 3-state `[M]` cycling.
- `main.py`: `KungFuMontenegroGame` orchestrating Tour, Bonus Round, Strike Clashes, Single Duels, 2P Local Duels, and `headless=True` test mode.
- `generate_docs_assets.py`: Exports all 4 `1280x720` stage screenshots, bonus round screenshot, menu, hitbox diagram, conceptual combat diagram, architecture diagram, and `256x256` app icon into `docs/`.
- `build.sh` & `install_desktop.sh`: Automated `PyInstaller` build and Linux Mint `.desktop` installer.
- `tests/test_combat.py`: 12 automated `pytest` tests covering combat, strike clashes, outfit cycling, gamepad polling, referee calls, diagonal punch, buffered somersaults, reverse back kicks, tour belt promotion, bonus ball deflection, and jump physics.
