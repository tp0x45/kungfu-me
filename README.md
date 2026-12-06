# KungFu Montenegro (`kungfu-me` v0.9.10)

A 16-bit Neo-Geo inspired martial arts arcade game built in Python (`pygame`) across **8 iconic Montenegrin arenas** (**Jadran Coast**, **Skadar Lake**, **Durmitor**, **Podgorica City Kvart**, **Kotor Bay**, **Ulcinj Coast**, **Lovćen & Cetinje**, and **Prokletije & Komovi**), featuring half-point (`0.5`) and full-point (`1.0`) referee calls, a traditional Montenegrin attire referee sprite bank, an interactive Practice & Tutorial mode, selectable male/female fighters, diverse opponents, a ball-deflection bonus round, and automated `pytest` tests.

## Highlights (`v0.9.10`)
* **8 Montenegrin Arenas:** Added **Kotor Bay**, **Ulcinj Coast**, **Lovćen / Cetinje**, and **Prokletije & Komovi** with distinct procedural backdrops and `assets/stages/` auto-loading.
* **Diverse Opponents & Character Selection (`[G]`):** Toggle P1 between **LEE [M]** and **JELENA [F]**, cycle 5 outfits (`[C]`), and face distinct Tour/Single-Duel rivals (`BOJAN`, `MILENA`, `VUK`, `MASTER MARKO`) with unique attire, hair tints, and subtle AI styles.
* **Polished Practice Dojo (`practice.py`):** Widened, text-wrapped tutorial overlay (`880px`) with separate key-hint line so instructions never clip outside the box.
* **Fast Disk-Cached Alpha-Safe Sprites (`sprites.py`):** Instant repeat startups via `.sprite_cache/` with clean per-pixel transparency.

## Quick Start & Tests
```bash
cd /home/tomo/Dropbox/code/kungfu-me
source .venv/bin/activate
pytest -v
python main.py
```

## License
Open-source under the MIT License (`LICENSE`).
