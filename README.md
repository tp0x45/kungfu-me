# KungFu Montenegro (`kungfu-me` v0.9.9)

A 16-bit Neo-Geo inspired martial arts arcade game built in Python (`pygame`) across iconic Montenegrin arenas (**Jadran Coast**, **Skadar Lake**, **Durmitor**, and **Podgorica — City Kvart Night**), featuring half-point (`0.5`) and full-point (`1.0`) referee calls, a traditional Montenegrin attire referee sprite bank (`assets/sprites/referee.png`), an interactive Practice & Tutorial session (`practice.py`), belt progression, a ball-deflection bonus round, keyboard and gamepad support, and automated `pytest` tests.

## Highlights (`v0.9.9`)
* **Faster Vectorized Sprite Pipeline (`sprites.py`):** Uses NumPy `pygame.surfarray` buffers for background removal and outfit/P2-AI auburn hair/beard recoloring, plus `preload_sprites()` for faster startup.
* **Interactive Practice & Tutorial (`practice.py`):** Step-by-step drills for jabs, low punches, diagonal punches, side/high kicks, low sweeps, reverse back kicks, and flips, or toggleable free sparring (`[T]` / `[N]`) with zero point-limit interruptions.
* **Traditional Montenegrin Referee Sprite (`assets/sprites/referee.png`):** Renders the referee in traditional Montenegrin attire across 4 poses with `gaze_dir` facing and vector fallback.
* **Modes & Debug Tools:** Includes `1P vs CPU`, `TOUR` (with ball-deflection bonus round), `2P LOCAL`, `PRACTICE`, gamepad support (`gamepad.py`), audio toggle (`[M]`), and hitbox/hurtbox overlay (`[F2]`).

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
