# KungFu Montenegro (`kungfu-me`)

A 16-bit Neo-Geo style arcade martial arts duel set across iconic Montenegrin locations (**Jadran Coast**, **Skadar Lake**, **Durmitor**, and **Podgorica — City Kvart Night**), complete with half-point and full-point referee calls, belt progression, a bonus ball-deflection challenge, local/CPU/Tour modes, and gamepad support.

## Key Features (`v0.9.6`)
* **16-Bit Neo-Geo Fighter Sprite Pipeline (`sprites.py`):** Loads and segments fighter poses from `assets/sprites/fighter_p1.png` using connected-component extraction after flood-fill background removal, keeping full extended fists, kicks, and low sweeps intact without neighboring pose bleed.
* **Distinct Player 2 & AI Recoloring:** Automatically renders Player 2 and AI opponents with warm auburn-brown hair and beard tones paired with a classic white gi and red belt, while supporting outfit cycling (`[C]`).
* **Montenegrin Stages & Atmosphere:** Play across Jadran Coast (Sveti Stefan & Bar), Skadar Lake (Virpazar & Vranjina), Durmitor (Crno Jezero & Bobotov Kuk), and Podgorica (City Kvart Night) with stage reflections and dynamic audio (`SFX + MUSIC`, `SFX ONLY`, `MUTED`).
* **Combat System & Game Modes:** Supports `1P vs CPU`, `TOUR` (belt ladder with bonus round), and `2P LOCAL`, including jabs, diagonal punches, low punches, side/high kicks, sweeps, reverse back kicks, flips, and `[F2]` hitbox/hurtbox debug overlay.

## Project Structure
* `main.py` — Main game loop, menus, round/match state machine, and input handling
* `fighter.py` — Fighter physics, state transitions, move frame data, and hit/block resolution
* `sprites.py` — Connected-component sprite sheet slicer, palette recolorer, and pose renderer
* `renderer.py` — Stage backdrops, HUD, referee rendering, and `[F2]` debug overlay
* `bonus.py` — IK-inspired ball deflection bonus round
* `audio.py` — Procedural/synthesized retro SFX and background music controller
* `gamepad.py` — Controller/gamepad polling and mapping
* `config.py` — Constants, stage definitions, move data, palettes, and version (`0.9.6`)
* `tests/test_combat.py` — Automated `pytest` suite covering combat, referee scoring, belts, bonus round, and sprites
* `build.sh` & `install_desktop.sh` — PyInstaller standalone Linux build and `.desktop` launcher installation

## Setup & Running (Linux Mint / Python 3.12)

```bash
cd /home/tomo/Dropbox/code/kungfu-me
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v
python main.py
```

## Building & Desktop Installation

```bash
./build.sh
./install_desktop.sh
```

## License
Released under the MIT License. See `LICENSE` for details.
