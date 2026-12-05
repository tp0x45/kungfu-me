# KungFu Montenegro (`kungfu-me`) — v0.8.0

**KungFu Montenegro** is a native **1280×720 HD** 16-bit Neo-Geo style arcade martial-arts duel game built in Python and Pygame. Combining the classic C64/Amiga *International Karate+* 8-way + Fire control system with *Bruce Lee* street-fighting acrobatics, it features 16-bit pixel-art scenic backdrops of Montenegro (`assets/stages/`), realistic 1:7 proportional cel-shaded fighters, selectable outfits, simultaneous strike clashes, USB/Bluetooth gamepad support, an animated Referee in traditional Montenegrin folk costume, *IK+* ball-deflection bonus rounds, belt progression, and FM + Karplus-Strong NumPy audio.

![Jadran Coast Stage](docs/stage_1_jadran.png)

## Iconic Montenegrin Arenas & Bonus Mode (1280×720 HD)

| Stage / Mode | Asset File (`assets/stages/`) | Visual & Gameplay Highlights |
| :--- | :--- | :--- |
| **Stage 1** | `stage_1_jadran.png` / `.jpg` | **Jadran Coast (Sveti Stefan & Bar):** Golden sunset over the Adriatic Sea, fortified islet, mountain reflections, and wooden pier. |
| **Stage 2** | `stage_2_skadar.png` / `.jpg` | **Skadar Lake (Virpazar & Vranjina):** Misty morning over emerald lake waters, old stone bridge arches, water lilies, wooden boat, and Vranjina islands. |
| **Stage 3** | `stage_3_durmitor.png` / `.jpg` | **Durmitor (Crno Jezero & Bobotov Kuk):** Alpine twilight with snow-capped limestone peaks, pine forest, glacial lake reflections, and stone trail. |
| **Stage 4** | `stage_4_city_kvart.png` / `.jpg` | **Podgorica (City Kvart Night):** Modern urban night plaza with illuminated apartment blocks, streetlamps, neon café signs, and wet asphalt reflections. |
| **Bonus Round** | *Dynamic Stage Overlay* | **IK+ Ball Deflection Challenge:** Reflex mini-game between Tour stages where you deflect high and low incoming spheres. |

| Skadar Lake | Durmitor | IK+ Ball Deflect Bonus |
| :---: | :---: | :---: |
| ![Skadar Lake](docs/stage_2_skadar.png) | ![Durmitor](docs/stage_3_durmitor.png) | ![Bonus Round](docs/screenshot_bonus.png) |

## Conceptual Combat Model & Architecture

![Conceptual Combat Diagram](docs/conceptual_combat_diagram.png)

![Architecture Diagram](docs/architecture_diagram.png)

## Installation, Packaging & Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Run automated test suite (12 tests)
pytest -v

# Build standalone binary (with bundled assets/) & install Linux Mint launcher
chmod +x build.sh install_desktop.sh
./build.sh
./install_desktop.sh
```

## License

MIT License — Copyright (c) 2026 Tomo Popović. See [LICENSE](LICENSE) for details.
