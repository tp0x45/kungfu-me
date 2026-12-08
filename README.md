# KungFu Montenegro (`kungfu-me` v1.1.0)

A retro-inspired 16-bit martial arts arcade game built in Python (`pygame`) across **8 Montenegrin arenas**, featuring half-point (`0.5`) and full-point (`1.0`) referee calls, a traditional Montenegrin attire referee, selectable male/female fighters, looping Tour cycles with belt promotions, persistent high scores, an interactive Practice Dojo, and a ball-deflection bonus round.

![Jadran Coast Duel](docs/screenshots/screen_jadran_duel.png)
![Durmitor Tournament Stage](docs/screenshots/screen_durmitor_tour.png)

## Key Features
* **8 Montenegrin Arenas:** Jadran Coast, Skadar Lake, Durmitor, Podgorica City Kvart, Kotor Bay, Ulcinj Coast, Lovćen & Cetinje, and Prokletije & Komovi.
* **Looping Tour Cycles & Belt Ranks:** Clear all 8 arenas to promote through `WHITE` -> `YELLOW` -> `GREEN` -> `BLUE` -> `PURPLE` -> `BROWN` -> `RED` -> `BLACK BELT` cycles against faster, tougher AI rivals.
* **Persistent High Scores & Fast Startup:** Immediate startup splash screen (`assets/splash.png`), user cache (`~/.cache/kungfu-me/`), and persistent local records (`~/.local/share/kungfu-me/highscores.json`).
* **Fighters, Referee & Modes:** Male (`fighter_p1.png`) and female (`fighter_f1.png`) 6-pose sprite sheets, 5 outfits (`[C]`), P1 character toggle (`[G]`), Montenegrin attire referee (`referee.png`), `1P TOUR`, `1P SINGLE DUEL`, `2P LOCAL DUEL`, `BONUS`, and `PRACTICE`.

## Quick Start
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v
python main.py