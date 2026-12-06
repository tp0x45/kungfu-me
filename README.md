# KungFu Montenegro (`kungfu-me` v0.9.7)

A 16-bit Neo-Geo inspired martial arts arcade game in Python (`pygame`) set across Montenegrin arenas (**Jadran Coast**, **Skadar Lake**, **Durmitor**, and **Podgorica — City Kvart Night**), featuring half-point and full-point referee calls, belt progression, bonus ball deflection, keyboard/gamepad controls, dynamic P2/AI auburn styling, and automated `pytest` tests.

## In-Game Screenshots
* **Coastal Duel — Jadran Coast (Sveti Stefan & Bar):**
  ![Jadran Coast Duel](docs/screenshots/screen_jadran_duel.png)
* **Tournament Stage — Durmitor (Crno Jezero & Bobotov Kuk):**
  ![Durmitor Tour Mode](docs/screenshots/screen_durmitor_tour.png)
* **Local 2P Match — Podgorica (City Kvart Night):**
  ![Podgorica City Kvart Night](docs/screenshots/screen_city_kvart_local.png)

## Architecture, Sprite Animation & Audio Diagrams
* **System Architecture:**
  ![System Architecture](docs/diagrams/architecture.png)
* **Sprite Animation & P2 Recoloring Concept:**
  ![Sprite Animation Concept](docs/diagrams/sprite_animation_concept.png)
* **Audio & Event Pipeline:**
  ![Audio Pipeline](docs/diagrams/audio_pipeline.png)

## Sliced Fighter Poses (`00`–`05`)
Generated via `python slice_preview.py` from `assets/sprites/fighter_p1.png` using connected-component extraction without neighbor bleed:
* **Pose `#00` — Stance:** ![Pose 00 Stance](docs/sliced_poses/pose_00.png)
* **Pose `#01` — Punch:** ![Pose 01 Punch](docs/sliced_poses/pose_01.png)
* **Pose `#02` — Diagonal Punch:** ![Pose 02 Diagonal Punch](docs/sliced_poses/pose_02.png)
* **Pose `#03` — High Kick:** ![Pose 03 High Kick](docs/sliced_poses/pose_03.png)
* **Pose `#04` — Sweep / Crouch:** ![Pose 04 Sweep](docs/sliced_poses/pose_04.png)
* **Pose `#05` — Block:** ![Pose 05 Block](docs/sliced_poses/pose_05.png)

## Quick Start & Release Check
```bash
cd /home/tomo/Dropbox/code/kungfu-me
source .venv/bin/activate
python slice_preview.py
pytest -v
python main.py
```
