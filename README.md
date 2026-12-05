# KungFu Montenegro (`kungfu-me`) — v0.7.0

**KungFu Montenegro** is a native **1280×720 HD** 16-bit arcade martial-arts duel game built in Python and Pygame. Inspired by the classic C64/Amiga *International Karate+* 8-way + Fire control system and *Bruce Lee* street-fighting acrobatics, it features tapered 4-tone cel-shaded fighters, selectable martial-arts outfits, simultaneous strike clashes, USB/Bluetooth gamepad support, an animated Referee in traditional Montenegrin folk costume, *IK+* ball-deflection bonus rounds, belt progression, FM + Karplus-Strong NumPy audio, and four iconic Montenegrin arenas.

![Jadran Coast Stage](docs/stage_1_jadran.png)

## Iconic Montenegrin Arenas & Bonus Mode (1280×720 HD)

| Stage / Mode | Location | Visual & Gameplay Highlights |
| :--- | :--- | :--- |
| **Stage 1** | **Jadran Coast (Sveti Stefan & Bar)** | Golden sunset over the Adriatic Sea, fortified islet, mountain water reflections, sailboat, lighthouse, and seagulls. |
| **Stage 2** | **Skadar Lake (Virpazar & Vranjina)** | Morning mist over emerald waters, conical lake islands with reflections, stone arches, reeds, water lilies, and drifting *čun*. |
| **Stage 3** | **Durmitor (Crno Jezero & Bobotov Kuk)** | Alpine twilight with snow-capped limestone peaks, glacial lake reflections, mountain lodge, and pine shoreline. |
| **Stage 4** | **Podgorica (City Kvart Night)** | Modern night plaza with lit apartment blocks, glass storefronts, neon café/dojo signs, traffic lights, and wet pavement reflections. |
| **Bonus Round** | **IK+ Ball Deflection Challenge** | Reflex mini-game between Tour stages (and selectable from the menu) where you deflect high and low incoming spheres. |

| Skadar Lake | Durmitor | IK+ Ball Deflect Bonus |
| :---: | :---: | :---: |
| ![Skadar Lake](docs/stage_2_skadar.png) | ![Durmitor](docs/stage_3_durmitor.png) | ![Bonus Round](docs/screenshot_bonus.png) |

## Conceptual Combat Model & Architecture

![Conceptual Combat Diagram](docs/conceptual_combat_diagram.png)

![Architecture Diagram](docs/architecture_diagram.png)

| File / Script | Responsibility |
| :--- | :--- |
| `main.py` | Game loop, Montenegro Tour ladder, simultaneous strike clash resolution, belt rank promotion, and input polling. |
| `config.py` | Native `1280x720` HD constants, four Montenegrin stage definitions (`STAGES`), `FIGHTER_OUTFITS`, `BELT_RANKS`, and `MOVES`. |
| `fighter.py` | Fighter FSM, 75 ms diagonal input buffer, somersault physics, side-switching, and belt-scaled AI. |
| `gamepad.py` | Hot-plug USB/Bluetooth `pygame.joystick` driver for Player 1 and Player 2. |
| `bonus.py` | *IK+*-inspired `BonusBallChallenge` high/low ball deflection mini-game. |
| `sprites.py` | Tapered 4-tone cel-shaded HD martial artist renderer with sculpted facial profile and Montenegrin folk-costume Referee. |
| `renderer.py` | Native `1280x720` renderer, parallax Montenegrin backdrops, mountain water reflections, `[F1]` guide, and `[F2]` hitboxes. |
| `audio.py` | Procedural NumPy FM + Karplus-Strong synthesizer with metallic strike clash and 3-state `[M]` audio toggle. |
| `build.sh` | Runs `pytest`, regenerates `docs/` assets and icon, and builds standalone binary `dist/kungfu-me` via `PyInstaller`. |
| `install_desktop.sh` | Installs `kungfu-me` to `~/.local/bin/`, copies the `256x256` icon, and registers a Linux desktop menu launcher. |

## Installation, Packaging & Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Run automated test suite (12 tests)
pytest -v

# Build standalone binary & install Linux Mint desktop launcher
chmod +x build.sh install_desktop.sh
./build.sh
./install_desktop.sh
```

## License

MIT License — Copyright (c) 2026 Tomo Popović. See [LICENSE](LICENSE) for details.
