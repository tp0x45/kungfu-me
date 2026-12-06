# CONTEXT.md — Complete Reconstruction & Architecture Blueprint (`kungfu-me` v0.9.8)

## 1. Purpose & Reconstruction Guarantee
This document specifies the complete architecture, data structures, physics constants, move frame tables, sprite pipeline, referee sprite bank, audio/input subsystems, and test invariants of **KungFu Montenegro** (`kungfu-me`) so an AI system or developer can reconstruct the entire application from scratch with matching behavior.

## 2. Repository Layout
```text
kungfu-me/
├── assets/
│   └── sprites/
│       ├── fighter_p1.png        # 6-pose horizontal fighter sprite sheet
│       └── referee.png           # 4-pose horizontal Montenegrin attire referee sheet
├── docs/
│   ├── diagrams/
│   │   ├── architecture.png
│   │   ├── sprite_animation_concept.png
│   │   └── audio_pipeline.png
│   ├── screenshots/
│   │   ├── screen_jadran_duel.png
│   │   ├── screen_durmitor_tour.png
│   │   └── screen_city_kvart_local.png
│   └── sliced_poses/
│       ├── pose_00.png .. pose_05.png
│       └── sliced_poses_grid.png
├── tests/
│   └── test_combat.py
├── config.py
├── main.py
├── fighter.py
├── sprites.py
├── renderer.py
├── bonus.py
├── audio.py
├── gamepad.py
├── slice_preview.py
├── build.sh
├── install_desktop.sh
├── README.md
├── MANUAL.md
├── CHANGELOG.md
└── LICENSE
```

## 3. Core Constants & Physics (`config.py`)
* **Virtual Canvas & FPS:** `BASE_WIDTH = 1280`, `BASE_HEIGHT = 720`, `FPS = 60`, selectable resolutions `(1280, 720)`, `(1600, 900)`, `(1920, 1080)`.
* **Arena & Gravity:** `FLOOR_Y = 626`, `ARENA_LEFT = 115`, `ARENA_RIGHT = 1165`, `GRAVITY = 2650.0` (`px/s^2`), `JUMP_VELOCITY = -920.0`, `FLIP_VELOCITY = -970.0`, `WALK_SPEED = 320.0`, `RETREAT_SPEED = 270.0`, `FLIP_SPEED = 470.0`, `JUMP_BUFFER_WINDOW = 0.075`.
* **Match & Bonus Rules:** `POINTS_TO_WIN = 3.0`, `ROUND_TIME_SECONDS = 60.0`, `BONUS_ROUND_SECONDS = 25.0`, `AUDIO_MODES = ["SFX + MUSIC", "SFX ONLY", "MUTED"]`.
* **Outfits (`FIGHTER_OUTFITS`):** `DRAGON YELLOW`, `CLASSIC WHITE GI`, `ADRIATIC BLUE GI`, `SHADOW BLACK` (each defining `suit`, `shade`, `highlight`, `stripe`, `belt` RGB tuples).
* **Stages (`STAGES`):**
  1. `JADRAN` (`stage_1_jadran`) — Jadran Coast (Sveti Stefan & Bar)
  2. `SKADAR` (`stage_2_skadar`) — Skadar Lake (Virpazar & Vranjina)
  3. `DURMITOR` (`stage_3_durmitor`) — Durmitor (Crno Jezero & Bobotov Kuk)
  4. `CITY_KVART` (`stage_4_city_kvart`) — Podgorica (City Kvart Night)
* **Difficulty & Tour Ladder (`DIFFICULTY_LEVELS`, `TOUR_LADDER`):**
  * Belts: `WHITE BELT` (`reaction_time=0.40, block_chance=0.25, aggression=0.48, preferred_range=128`), `BROWN BELT` (`0.23, 0.56, 0.70, 116`), `BLACK BELT` (`0.13, 0.82, 0.86, 108`).
  * Tour stages: `BOJAN (BAR)` -> `NIKOLA (ZETA)` -> `VUK (DURMITOR)` -> `MASTER MARKO (PG)`.

## 4. Move Frame Data (`MOVES`)
| Move Key | Name | Startup (s) | Active (s) | Recovery (s) | Points | Reach (px) | Height Offset | Box H | Knockback | Knockdown | Low | Reverse |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `JAB` | Quick Jab | 0.06 | 0.10 | 0.14 | 0.5 | 96 | -132 | 34 | 150.0 | False | False | False |
| `PALM` | Dragon Palm | 0.10 | 0.12 | 0.18 | 1.0 | 114 | -124 | 42 | 290.0 | False | False | False |
| `DIAG_PUNCH` | Rising Diagonal Punch | 0.09 | 0.12 | 0.19 | 1.0 | 110 | -162 | 44 | 280.0 | True | False | False |
| `LOW_PUNCH` | Low Lunge Punch | 0.07 | 0.11 | 0.16 | 0.5 | 100 | -76 | 34 | 170.0 | False | True | False |
| `SIDE_KICK` | Side Kick | 0.11 | 0.13 | 0.21 | 1.0 | 136 | -114 | 42 | 350.0 | False | False | False |
| `HIGH_KICK` | Roundhouse Head Kick | 0.13 | 0.13 | 0.24 | 1.0 | 142 | -158 | 44 | 420.0 | True | False | False |
| `SWEEP` | Low Foot Sweep | 0.11 | 0.13 | 0.23 | 1.0 | 130 | -40 | 34 | 270.0 | True | True | False |
| `BACK_KICK` | Reverse Back Kick | 0.10 | 0.14 | 0.21 | 1.0 | 136 | -118 | 46 | 370.0 | True | False | True |
| `JUMP_KICK` | Flying Kick | 0.06 | 0.26 | 0.16 | 1.0 | 136 | -92 | 48 | 390.0 | True | False | False |

## 5. Sprite Sheet Slicing, Recoloring & Referee Sprites (`sprites.py`)
* **Fighter Pose Indices:** `0` (`POSE_STANCE`), `1` (`POSE_PUNCH`), `2` (`POSE_DIAG_PUNCH`), `3` (`POSE_HIGH_KICK`), `4` (`POSE_SWEEP`), `5` (`POSE_BLOCK`).
* **Segmentation Algorithm:**
  1. Load sheet onto `SRCALPHA` surface and flood-fill clear connected near-white background pixels (`r,g,b >= 235`) starting from outer edges.
  2. Build a 1px horizontal/vertical interior bridge mask (`bridged`) over `alpha > 24` so thin outlines do not split a single pose while keeping separate poses distinct.
  3. Extract 8-connected components sorted left-to-right (retaining up to 6 largest poses), trim to bounding box with `6px` alpha padding, and scale relative to `POSE_STANCE` height (`186px` baseline) with pose-aware caps (`214px` max height, `275px` max width).
* **Recoloring Cache:** Cached by `(pose_idx, suit_col, shade_col, auburn_hair)`. When `auburn_hair=True` (AI or P2), dark hair/beard pixels in head/beard vertical bands are shifted toward warm auburn-brown `(146, 68, 30)` scaled by pixel luminance, and non-default yellow suit pixels are mapped to `suit_col` / `shade_col`.
* **Referee Sprite Bank (`_RefereeSpriteBank`):** Loads `assets/sprites/referee.png` and extracts 4 poses (`0` idle guard, `1` 45-degree half-point arm raise, `2` high overhead full-point/winner arm raise, `3` wide spread arms for fight/stop), flipping horizontally according to `gaze_dir` and falling back cleanly to the traditional Montenegrin attire vector renderer when `referee.png` is absent.

## 6. Combat, Bonus Round, Audio & Gamepad Subsystems
* **Combat (`fighter.py`):** Evaluates attack phases (`startup` -> `active` -> `recovery`), checks active hitbox vs opponent hurtbox overlap, resolves simultaneous active strike clashes, enforces low/high block rules (`low=True` moves require crouching/low guard), applies horizontal knockback within arena bounds, triggers knockdown on `knockdown=True` moves, and awards `0.5` or `1.0` points.
* **Bonus Round (`bonus.py`):** `BonusBallChallenge` spawns `IncomingBall` trajectories toward the player; striking/deflecting balls scores bonus points within `BONUS_ROUND_SECONDS`.
* **Audio & Gamepad (`audio.py`, `gamepad.py`):** `audio.py` synthesizes/manages retro SFX and chiptune background audio under `AUDIO_MODES` (`[M]` to cycle). `gamepad.py` (`GamepadManager`) polls connected controllers and normalizes stick/hat/button inputs alongside keyboard controls.
* **Debug Overlay & Modes (`main.py`, `renderer.py`):** Supports `1P vs CPU`, `TOUR`, and `2P LOCAL`, outfit switching (`[C]`), audio toggling (`[M]`), pause (`[P]`/`[Esc]`), and hitbox/hurtbox visualization (`[F2]`).

## 7. Verification & Release Commands
```bash
cd /home/tomo/Dropbox/code/kungfu-me
source .venv/bin/activate
python slice_preview.py
pytest -v
python main.py
./build.sh
./install_desktop.sh
```
