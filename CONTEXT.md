# CONTEXT.md — Complete Reconstruction & Architecture Blueprint (`kungfu-me` v0.9.10)

## 1. Purpose & Reconstruction Guarantee
This document specifies the complete architecture, data structures, physics constants, move frame tables, alpha-safe disk-cached sprite pipeline, Montenegrin referee sprite bank, interactive practice tutorial, 8 Montenegrin stages, diverse opponent profiles, selectable fighter characters, and test invariants of **KungFu Montenegro** (`kungfu-me`).

## 2. Repository Layout
```text
kungfu-me/
├── assets/
│   ├── sprites/
│   │   ├── fighter_p1.png        # 6-pose horizontal fighter sprite sheet
│   │   └── referee.png           # 4-pose horizontal Montenegrin attire referee sheet
│   └── stages/
│       └── stage_1_jadran.png .. stage_8_prokletije.png (procedural fallback if absent)
├── docs/
│   ├── diagrams/
│   ├── screenshots/
│   └── sliced_poses/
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

## 3. Core Constants, 8 Stages & Roster (`config.py`)
* **Version:** `VERSION = "0.9.10"`
* **Canvas & Physics:** `BASE_WIDTH = 1280`, `BASE_HEIGHT = 720`, `FPS = 60`, `FLOOR_Y = 626`, `ARENA_LEFT = 115`, `ARENA_RIGHT = 1165`, `GRAVITY = 2650.0`, `JUMP_VELOCITY = -920.0`, `FLIP_VELOCITY = -970.0`, `WALK_SPEED = 320.0`, `RETREAT_SPEED = 270.0`, `FLIP_SPEED = 470.0`, `JUMP_BUFFER_WINDOW = 0.075`.
* **8 Montenegrin Stages (`STAGES`):** `JADRAN`, `SKADAR`, `DURMITOR`, `CITY_KVART`, `KOTOR`, `ULCINJ`, `LOVCEN`, `PROKLETIJE` (each with custom procedural backdrop fallback in `renderer.py` and `asset_stem` support in `assets/stages/`).
* **Selectable P1 Characters (`PLAYER_CHARACTERS`, `[G]` in Menu):** `LEE (P1) [M]` and `JELENA (P1) [F]`, sharing identical hitboxes/hurtboxes and `MOVES` frame data for fair balance.
* **Outfits & Diverse Opponents (`FIGHTER_OUTFITS`, `TOUR_LADDER`, `SINGLE_DUEL_PROFILES`):** 5 outfits (`DRAGON YELLOW`, `CLASSIC WHITE GI`, `ADRIATIC BLUE GI`, `SHADOW BLACK`, `CRIMSON MONTENEGRO`) and distinct Tour/Single rivals (`BOJAN`, `MILENA`, `VUK`, `MASTER MARKO`) with unique outfits, hair styles (`black`, `auburn`, `chestnut`, `silver`), genders, and subtle AI modifiers (`aggression_mult`, `block_mult`, `range_delta`).

## 4. Sprite Pipeline, Referee & Practice Mode (`sprites.py`, `practice.py`)
* **Alpha-Safe Disk Cache:** `_BaseComponentSpriteBank` caches segmented poses in `.sprite_cache/` keyed by file size and mtime, eliminating slow repeat startups while preserving per-pixel alpha transparency during suit/hair recoloring and subtle `body_scale` scaling.
* **Interactive Practice (`practice.py`):** `PracticeSession` uses a wide `880px` wrapped HUD panel (`_wrap_text`) so instructions and key hints never overflow, supporting 8 drills (`[T]` toggle tutorial/free, `[N]` next drill) with automatic score clamping.

## 5. Verification Commands
```bash
cd /home/tomo/Dropbox/code/kungfu-me
source .venv/bin/activate
pytest -v
python main.py
```
