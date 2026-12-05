# KungFu Montenegro (`kungfu-me`) — v0.3.0

**KungFu Montenegro** is a 16-bit arcade martial-arts duel game built in Python and Pygame. Inspired by the classic C64 *International Karate* 8-way + Fire control system and *Bruce Lee* street-fighting acrobatics, it features crisp 2x pixel-art fighters, front and back somersaults, side-switching reverse strikes, procedural NumPy audio, and four iconic Montenegrin arenas.

![Jadran Coast Stage](docs/stage_1_jadran.png)

## Iconic Montenegrin Arenas

| Stage | Location | Visual Atmosphere |
| :--- | :--- | :--- |
| **Stage 1** | **Jadran Coast (Sveti Stefan & Bar)** | Golden sunset over the Adriatic Sea, peninsula silhouette, lighthouse, and pier reflections. |
| **Stage 2** | **Skadar Lake (Virpazar & Vranjina)** | Morning mist over emerald waters, conical lake islands, stone arches, water lilies, and drifting *čun*. |
| **Stage 3** | **Durmitor (Crno Jezero & Bobotov Kuk)** | Alpine twilight with snow-capped limestone peaks, pine forest shoreline, and mountain lake ripples. |
| **Stage 4** | **Podgorica (City Kvart Night)** | Modern night plaza with lit apartment blocks, neon café/dojo signs, and wet pavement reflections. |

| Skadar Lake | Durmitor | Podgorica City Kvart |
| :---: | :---: | :---: |
| ![Skadar Lake](docs/stage_2_skadar.png) | ![Durmitor](docs/stage_3_durmitor.png) | ![City Kvart](docs/stage_4_city_kvart.png) |

## Controls at a Glance

- **Player 1 (Primary):** `Arrow Keys` to move/jump/flip, **`Space` or `Z`** (Fire / 8-way IK attacks), **`X`** (Kick shortcut).
- **Player 2 (Local 2P):** `W / A / S / D` to move/jump/flip, **`F`** (Fire / 8-way IK attacks), **`G`** (Kick shortcut).
- **Acrobatics & Side Switching:** Hold `Up + Forward` for a **Front Somersault** over your opponent to switch sides, or `Up + Back` for a **Backflip**. Use `Back + Fire` for a **Reverse Back Kick** when an opponent lands behind you.

## Architecture Overview

![Architecture Diagram](docs/architecture_diagram.png)

| Module | Responsibility |
| :--- | :--- |
| `main.py` | Game loop, Montenegro Tour ladder, match state machine, input polling (`Arrows` P1 / `WASD` P2). |
| `config.py` | Resolution presets, four Montenegrin stage definitions (`STAGES`), AI belt presets, and `MOVES` frame data. |
| `fighter.py` | Fighter FSM, somersault physics, side-switching, hitbox/hurtbox geometry, and belt-scaled AI. |
| `sprites.py` | Crisp 2x outlined & shaded 16-bit pixel-art character sprite generator and rotation cache. |
| `renderer.py` | Offscreen `640x360` arcade renderer, parallax Montenegrin backdrops, reflections, particles, and `[F1]` guide. |
| `audio.py` | Procedural NumPy sound generator with 3-state `[M]` audio toggle (`SFX + MUSIC`, `SFX ONLY`, `MUTED`). |

## Installation & Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Run automated test suite (8 tests)
pytest -v

# Regenerate screenshots and diagrams in docs/
python generate_docs_assets.py

# Launch KungFu Montenegro
python main.py
```

## License

MIT License — Copyright (c) 2026 Tomo Popović. See [LICENSE](LICENSE) for details.
