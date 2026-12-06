# KungFu Montenegro (`kungfu-me` v0.9.8)

A 16-bit Neo-Geo inspired martial arts arcade game built in Python (`pygame`) across iconic Montenegrin arenas (**Jadran Coast**, **Skadar Lake**, **Durmitor**, and **Podgorica — City Kvart Night**), featuring half-point (`0.5`) and full-point (`1.0`) referee calls, a traditional Montenegrin attire referee sprite bank (`assets/sprites/referee.png`), belt progression, an IK+-style ball deflection bonus round, keyboard and gamepad support, and automated `pytest` tests.

## Highlights (`v0.9.8`)
* **Connected-Component Sprite Pipeline (`sprites.py`):** Extracts poses `00..05` from `assets/sprites/fighter_p1.png` without neighbor bleed while preserving extended punches, high kicks, low sweeps, and `FLOOR_Y` grounding.
* **Traditional Montenegrin Referee Sprite (`assets/sprites/referee.png`):** Renders the referee in traditional Montenegrin attire (red džamadan with gold embroidery, Montenegrin cap, white shirt, and dark blue dimije) across idle, half-point, full-point/winner, and spread-arm poses with automatic facing (`gaze_dir`) and vector fallback.
* **Distinct Player 2 / AI Styling & Outfit Cycling:** Renders AI and Player 2 with warm auburn-brown hair and beard tones, white gi, and red belt, with `[C]` outfit cycling across `DRAGON YELLOW`, `CLASSIC WHITE GI`, `ADRIATIC BLUE GI`, and `SHADOW BLACK`.
* **Modes & Debug Tools:** Includes `1P vs CPU`, `TOUR` (with ball-deflection bonus round), `2P LOCAL`, gamepad support (`gamepad.py`), audio mode toggle (`[M]`), and hitbox/hurtbox overlay (`[F2]`).

## Screenshots
* **Coastal Duel — Jadran Coast (`docs/screenshots/screen_jadran_duel.png`):**
  ![Jadran Coast Duel](docs/screenshots/screen_jadran_duel.png)
* **Tournament Stage — Durmitor (`docs/screenshots/screen_durmitor_tour.png`):**
  ![Durmitor Tour Mode](docs/screenshots/screen_durmitor_tour.png)
* **Local 2P Match — Podgorica City Kvart (`docs/screenshots/screen_city_kvart_local.png`):**
  ![Podgorica City Kvart Night](docs/screenshots/screen_city_kvart_local.png)

## Architecture, Sprite Animation & Audio Diagrams
* **System Architecture (`docs/diagrams/architecture.png`):**
  ![System Architecture](docs/diagrams/architecture.png)
* **Sprite Animation & Recoloring Concept (`docs/diagrams/sprite_animation_concept.png`):**
  ![Sprite Animation Concept](docs/diagrams/sprite_animation_concept.png)
* **Audio & Event Pipeline (`docs/diagrams/audio_pipeline.png`):**
  ![Audio Pipeline](docs/diagrams/audio_pipeline.png)

## Sliced Poses (`docs/sliced_poses/`)
Generated via `python slice_preview.py`:
* **Pose `#00` — Stance:** ![Pose 00 Stance](docs/sliced_poses/pose_00.png)
* **Pose `#01` — Punch:** ![Pose 01 Punch](docs/sliced_poses/pose_01.png)
* **Pose `#02` — Diagonal Punch:** ![Pose 02 Diagonal Punch](docs/sliced_poses/pose_02.png)
* **Pose `#03` — High Kick:** ![Pose 03 High Kick](docs/sliced_poses/pose_03.png)
* **Pose `#04` — Sweep / Crouch:** ![Pose 04 Sweep](docs/sliced_poses/pose_04.png)
* **Pose `#05` — Block:** ![Pose 05 Block](docs/sliced_poses/pose_05.png)

## Quick Start, Tests & Build
```bash
cd /home/tomo/Dropbox/code/kungfu-me
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python slice_preview.py
pytest -v
python main.py
./build.sh
./install_desktop.sh
```

## License
Open-source under the MIT License (`LICENSE`).
