# CONTEXT.md — Project Context & Architecture Handoff (`kungfu-me` v0.9.7)

## Overview
**KungFu Montenegro** (`kungfu-me`) is a 16-bit Neo-Geo inspired martial arts arcade game built in Python with `pygame`, set across iconic Montenegrin arenas (**Jadran Coast**, **Skadar Lake**, **Durmitor**, **Podgorica — City Kvart Night**), featuring half-point (`0.5`) and full-point (`1.0`) referee calls, belt progression, an IK+-style ball deflection bonus round, keyboard and gamepad controls, connected-component sprite slicing with dynamic P2/AI auburn styling, and a `pytest` test suite.

## Module Map
* `main.py` — Main loop, state machine (`MENU`, `STAGE_SELECT`, `FIGHT`, `BONUS`, `ROUND_OVER`, `MATCH_OVER`, `PAUSED`), input routing, and `[F2]` hitbox/hurtbox debug overlay.
* `config.py` — Version metadata (`VERSION = "0.9.7"`), virtual resolution (`1280x720` / `BASE_WIDTH`), `FLOOR_Y = 626`, `MOVES` frame data (`startup`, `active`, `recovery`, `points`, `reach`, `knockback`, `knockdown`, `low`, `reverse`), `FIGHTER_OUTFITS`, `BELT_RANKS`, and `STAGES`.
* `fighter.py` — Fighter physics, movement, crouching, jumping, flips, attacks, blocking, simultaneous strike clashes, and hitbox/hurtbox geometry.
* `sprites.py` — Sprite sheet loader (`assets/sprites/fighter_p1.png`), white-background flood removal, connected-component pose segmentation (`_extract_pose_components`), pose-aware grounding at `FLOOR_Y`, floor reflections, and dynamic suit + P2/AI auburn hair/beard recoloring.
* `renderer.py` — Stage backdrops, floor reflections, referee animations, fighter rendering (`render_fighter_hd`), and arcade HUD.
* `bonus.py` — Ball deflection bonus challenge (`BonusBallChallenge`, `IncomingBall`) during Tour progression.
* `audio.py` — Procedural 16-bit SFX and chiptune music playback engine (`SFX + MUSIC`, `SFX ONLY`, `MUTED` via `[M]`).
* `gamepad.py` — Controller/gamepad detection and axis/button polling (`GamepadManager`).
* `slice_preview.py` — Exports individual pose PNGs (`docs/sliced_poses/pose_00.png`..`pose_05.png`) and contact sheet (`docs/sliced_poses_grid.png`).
* `tests/test_combat.py` — Automated `pytest` suite covering combat mechanics, clashes, outfit cycling, gamepads, referee calls, belt progression, bonus ball deflection, and sprite bank safety.

## Visual & Audio Architecture Diagrams
* **System Architecture (`docs/diagrams/architecture.png`):**
  ![System Architecture](docs/diagrams/architecture.png)
* **Sprite Animation & P2 Recoloring Concept (`docs/diagrams/sprite_animation_concept.png`):**
  ![Sprite Animation Concept](docs/diagrams/sprite_animation_concept.png)
* **Audio & Event Pipeline (`docs/diagrams/audio_pipeline.png`):**
  ![Audio Pipeline](docs/diagrams/audio_pipeline.png)

## Screenshots & Sliced Poses
* **Screenshots:** `docs/screenshots/screen_jadran_duel.png`, `docs/screenshots/screen_durmitor_tour.png`, `docs/screenshots/screen_city_kvart_local.png`
* **Sliced Poses:** `docs/sliced_poses/pose_00.png` .. `docs/sliced_poses/pose_05.png`

## Verification, Build & Release Workflow
```bash
cd /home/tomo/Dropbox/code/kungfu-me
source .venv/bin/activate
python slice_preview.py
pytest -v
python main.py
./build.sh
./install_desktop.sh
```
