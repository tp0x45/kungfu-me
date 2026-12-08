# KungFu Montenegro (`kungfu-me` v1.1.0)

A 16-bit Neo-Geo inspired martial arts arcade game built in Python (`pygame`) across **8 Montenegrin arenas**, featuring half-point (`0.5`) and full-point (`1.0`) referee calls, a traditional Montenegrin attire referee, selectable male/female fighters, looping Tour cycles with belt promotions, persistent high scores, an interactive Practice Dojo, and an IK+-style ball-deflection bonus round.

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
```

For full controls, move lists, and mode guides, see [`MANUAL.md`](MANUAL.md). For system architecture and diagrams, see [`CONTEXT.md`](CONTEXT.md).

## Roadmap
* **Stage-Specific Fighters & Attire:** Dedicated male and female characters per Montenegrin stage, featuring distinct martial arts outfits and regional traditional attire.
* **Expanded Roster & Modes:** Additional character variations, deeper AI personalities, and optional tournament modifiers.

## AI & Tooling Disclosure
Generative AI (**Gemini**) was used as a collaborative development aid during prototyping, visual asset generation (16-bit splash artwork, stage backdrops, and fighter sprite sheets), code iteration, test writing, and documentation drafting, with all code, assets, and tests reviewed and verified on the target setup.

## License
MIT License (`LICENSE`).
