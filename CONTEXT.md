# CONTEXT.md — Architecture & Technical Blueprint (`kungfu-me` v1.1.2)

## 1. System Architecture
**KungFu Montenegro** (`kungfu-me`) is a modular 2D arcade fighting engine built on `pygame` at a native `1280x720` virtual canvas (`60 FPS`) with smooth scaling, horizontal parallax, immediate splash-screen initialization, lazy arena loading, and persistent local progression.

![System Architecture](docs/diagrams/architecture.png)

### Module Responsibilities
* `config.py`: Constants, physics parameters, `MOVES` frame data, 8 `STAGES`, 5 `FIGHTER_OUTFITS`, `PLAYER_CHARACTERS`, 8-stage `TOUR_LADDER`, `BELT_RANKS` / `get_belt_for_cycle()`, and `SINGLE_DUEL_PROFILES`.
* `main.py`: `KungFuMontenegroGame` state machine (`SPLASH` init -> `MENU`, `FIGHT`, `POINT_PAUSE`, `BONUS`, `VICTORY`), input routing, combat resolution, strike clash detection, run point scoring, and infinite Tour cycle progression.
* `scores.py`: `ScoreTracker` JSON persistence (`~/.local/share/kungfu-me/highscores.json`) storing `best_points`, `best_cycle`, and `best_belt`.
* `fighter.py`: `Fighter` physics, 75ms diagonal jump/flip buffer, hitboxes/hurtboxes, high/low guard rules, profile application, and cycle-scaled AI (`think_ai`).
* `sprites.py`: Alpha-safe connected-component pose slicer (`_BaseComponentSpriteBank`), bundled pre-baked pose support (`assets/sprite_cache/`) + user cache fallback (`~/.cache/kungfu-me/`), male (`fighter_p1.png`) and female (`fighter_f1.png`) 6-pose sprite banks, multi-tint suit/hair recoloring, and 4-pose Montenegrin referee bank (`referee.png`).
* `renderer.py`: `ArcadeRenderer` lazy backdrop loader (`assets/stages/stage_1_jadran`..`stage_8_prokletije`) with procedural fallbacks, parallax camera, particles, HUD (`PTS` / `BEST`), and overlays.
* `practice.py`: `PracticeSession` with 8 guided `TUTORIAL_DRILLS`, wrapped `880px` HUD panel, and score clamping.
* `bonus.py`, `audio.py`, `gamepad.py`: Ball-deflection bonus challenge, procedural retro audio engine, and USB/Bluetooth gamepad manager.

## 2. Sprite Animation & Recoloring Concept
![Sprite Animation Concept](docs/diagrams/sprite_animation_concept.png)

* **Fighter Poses (`00`–`05`):** Stance (`0`), Punch (`1`), Rising Diagonal Punch (`2`), High Kick (`3`), Sweep/Crouch (`4`), Block (`5`).
* **Referee Poses (`00`–`03`):** Idle (`0`), Half Point (`1`), Full Point / Winner (`2`), Fight / Stop Spread (`3`).
* **Gender-Aware Bank Selection:** `_get_bank(gender)` loads `assets/sprites/fighter_f1.png` for `gender == "F"` and falls back safely to `assets/sprites/fighter_p1.png` if absent, preserving identical hitboxes and `MOVES` frame data.

![Sliced Poses Overview](docs/sliced_poses_grid.png)

## 3. Audio & Event Pipeline
![Audio Pipeline](docs/diagrams/audio_pipeline.png)

## 4. Core Physics & Move Frame Data
* **Physics:** `FLOOR_Y = 626`, `ARENA_LEFT = 115`, `ARENA_RIGHT = 1165`, `GRAVITY = 2650.0`, `JUMP_VELOCITY = -920.0`, `FLIP_VELOCITY = -970.0`, `WALK_SPEED = 320.0`, `RETREAT_SPEED = 270.0`, `FLIP_SPEED = 470.0`, `POINTS_TO_WIN = 3.0`.
* **Moves (`MOVES`):** `JAB` (0.5), `LOW_PUNCH` (0.5, low), `PALM` (1.0), `DIAG_PUNCH` (1.0, knockdown), `SIDE_KICK` (1.0), `HIGH_KICK` (1.0, knockdown), `SWEEP` (1.0, low, knockdown), `BACK_KICK` (1.0, reverse, knockdown), `JUMP_KICK` (1.0, knockdown).

## 5. Build, Desktop Install & Verification
```bash
source .venv/bin/activate
pytest -v
python generate_docs_assets.py
./build.sh
./install_desktop.sh
```
