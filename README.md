# KungFu Montenegro (`kungfu-me`) — v0.4.0

**KungFu Montenegro** is a native **1280×720 HD** 16-bit arcade martial-arts duel game built in Python and Pygame. Inspired by the classic C64 *International Karate* 8-way + Fire control system and *Bruce Lee* street-fighting acrobatics, it features articulated 3-phase attack animations, diagonal rising punches, buffered front and back somersaults, side-switching reverse strikes, procedural NumPy audio, and four iconic Montenegrin arenas.

![Jadran Coast Stage](docs/stage_1_jadran.png)

## Iconic Montenegrin Arenas (1280×720 HD)

| Stage | Location | Visual Atmosphere |
| :--- | :--- | :--- |
| **Stage 1** | **Jadran Coast (Sveti Stefan & Bar)** | Golden sunset over the Adriatic Sea, fortified islet silhouette, lighthouse, seagulls, and pier reflections. |
| **Stage 2** | **Skadar Lake (Virpazar & Vranjina)** | Morning mist over emerald waters, conical lake islands, stone arches, water lilies, and drifting *čun*. |
| **Stage 3** | **Durmitor (Crno Jezero & Bobotov Kuk)** | Alpine twilight with snow-capped limestone peaks, pine forest shoreline, and glacial lake ripples. |
| **Stage 4** | **Podgorica (City Kvart Night)** | Modern night plaza with lit apartment blocks, neon café/dojo signs, streetlamps, and wet pavement reflections. |

| Skadar Lake | Durmitor | Podgorica City Kvart |
| :---: | :---: | :---: |
| ![Skadar Lake](docs/stage_2_skadar.png) | ![Durmitor](docs/stage_3_durmitor.png) | ![City Kvart](docs/stage_4_city_kvart.png) |

## Controls at a Glance

- **Player 1 (Primary):** `Arrow Keys` to move/jump/flip, **`Space` or `Z`** (Fire / 8-way IK attacks), **`X`** (Kick shortcut).
- **Player 2 (Local 2P):** `W / A / S / D` to move/jump/flip, **`F`** (Fire / 8-way IK attacks), **`G`** (Kick shortcut).
- **IK Diagonal Moves & Acrobatics:**
  - `Up + Forward + Fire` = **Rising Diagonal Punch** (classic IK diagonal uppercut)
  - `Up + Forward` (no button) = **Front Somersault** over opponent to switch sides
  - `Up + Back` (no button) = **Backflip** retreat
  - `Back + Fire` = **Reverse Back Kick** (strikes behind you after a side switch)

## Architecture Overview

![Architecture Diagram](docs/architecture_diagram.png)

| Module | Responsibility |
| :--- | :--- |
| `main.py` | Game loop, Montenegro Tour ladder, match state machine, input polling (`Arrows` P1 / `WASD` P2). |
| `config.py` | Native `1280x720` HD constants, four Montenegrin stage definitions (`STAGES`), AI belt presets, and `MOVES`. |
| `fighter.py` | Fighter FSM, 75 ms diagonal input buffer, somersault physics, side-switching, and belt-scaled AI. |
| `sprites.py` | Articulated HD 16-bit martial artist renderer with 3-phase limb kinematics and white strike motion arcs. |
| `renderer.py` | Native `1280x720` renderer, parallax Montenegrin backdrops, floor reflections, particles, `[F1]` guide, and `[F2]` hitboxes. |
| `audio.py` | Procedural NumPy sound generator with 3-state `[M]` audio toggle (`SFX + MUSIC`, `SFX ONLY`, `MUTED`). |

## Installation & Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Run automated test suite (9 tests)
pytest -v

# Regenerate 1280x720 HD screenshots and diagrams in docs/
python generate_docs_assets.py

# Launch KungFu Montenegro
python main.py
```

## License

MIT License — Copyright (c) 2026 Tomo Popović. See [LICENSE](LICENSE) for details.
