# CONTEXT.md — Complete Reconstruction & Architecture Blueprint (`kungfu-me` v0.9.9)

## 1. Purpose & Reconstruction Guarantee
This document specifies the complete architecture, data structures, physics constants, move frame tables, vectorized sprite pipeline, referee sprite bank, interactive practice tutorial, audio/input subsystems, and test invariants of **KungFu Montenegro** (`kungfu-me`) so an AI system or developer can reconstruct the entire application from scratch with matching behavior.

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
├── practice.py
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
* **Version:** `VERSION = "0.9.9"`
* **Virtual Canvas & FPS:** `BASE_WIDTH = 1280`, `BASE_HEIGHT = 720`, `FPS = 60`, selectable resolutions `(1280, 720)`, `(1600, 900)`, `(1920, 1080)`.
* **Arena & Gravity:** `FLOOR_Y = 626`, `ARENA_LEFT = 115`, `ARENA_RIGHT = 1165`, `GRAVITY = 2650.0` (`px/s^2`), `JUMP_VELOCITY = -920.0`, `FLIP_VELOCITY = -970.0`, `WALK_SPEED = 320.0`, `RETREAT_SPEED = 270.0`, `FLIP_SPEED = 470.0`, `JUMP_BUFFER_WINDOW = 0.075`.
* **Match & Bonus Rules:** `POINTS_TO_WIN = 3.0`, `ROUND_TIME_SECONDS = 60.0`, `BONUS_ROUND_SECONDS = 25.0`, `AUDIO_MODES = ["SFX + MUSIC", "SFX ONLY", "MUTED"]`.
* **Outfits (`FIGHTER_OUTFITS`):** `DRAGON YELLOW`, `CLASSIC WHITE GI`, `ADRIATIC BLUE GI`, `SHADOW BLACK` (`suit`, `shade`, `highlight`, `stripe`, `belt`).
* **Stages (`STAGES`):** `JADRAN`, `SKADAR`, `DURMITOR`, `CITY_KVART`.
* **Difficulty & Tour Ladder (`DIFFICULTY_LEVELS`, `TOUR_LADDER`):** `WHITE BELT`, `BROWN BELT`, `BLACK BELT`, and tour opponents `BOJAN (BAR)`, `NIKOLA (ZETA)`, `VUK (DURMITOR)`, `MASTER MARKO (PG)`.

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

## 5. Vectorized Sprite Slicing, Recoloring & Referee Sprites (`sprites.py`)
* **NumPy `pygame.surfarray` Pipeline:** Uses `pygame.surfarray.array3d`, `pygame.surfarray.array_alpha`, `pygame.surfarray.blit_array`, and `pygame.surfarray.pixels_alpha` for fast background removal and vectorized suit + P2/AI auburn hair/beard recoloring, plus `preload_sprites()` for eager warm-up.
* **Fighter Pose Indices:** `0` (`POSE_STANCE`), `1` (`POSE_PUNCH`), `2` (`POSE_DIAG_PUNCH`), `3` (`POSE_HIGH_KICK`), `4` (`POSE_SWEEP`), `5` (`POSE_BLOCK`).
* **Referee Sprite Bank (`_RefereeSpriteBank`):** Loads `assets/sprites/referee.png` and extracts 4 poses (`0` idle guard, `1` 45-degree half-point arm raise, `2` high overhead full-point/winner arm raise, `3` wide spread arms for fight/stop), flipping horizontally according to `gaze_dir` and falling back to traditional Montenegrin attire vector rendering if absent.

## 6. Practice & Tutorial Mode (`practice.py`)
* `PracticeSession` provides guided drills (`TUTORIAL_DRILLS` covering `JAB`, `LOW_PUNCH`, `DIAG_PUNCH`, `SIDE_KICK`, `SWEEP`, `BACK_KICK`, `HIGH_KICK`, and `FLIP`) as well as free dummy sparring without round point limits, keeping fighters inside arena bounds and clamping dummy/player points to `0.0`.

## 7. Combat, Bonus Round, Audio & Gamepad Subsystems
* **Combat (`fighter.py`):** Startup -> active -> recovery frame phases, active hitbox vs hurtbox checks, simultaneous active strike clashes, low/high block checks, horizontal knockback, knockdown, and `0.5`/`1.0` point awards.
* **Bonus Round (`bonus.py`), Audio (`audio.py`), Gamepad (`gamepad.py`), Main/Renderer (`main.py`, `renderer.py`):** Ball deflection challenge, procedural retro SFX/music with `[M]` mode cycling, `GamepadManager`, and `[F2]` hitbox/hurtbox debug overlay.

## 8. Verification & Release Commands
```bash
cd /home/tomo/Dropbox/code/kungfu-me
source .venv/bin/activate
python slice_preview.py
pytest -v
python main.py
./build.sh
./install_desktop.sh
```
