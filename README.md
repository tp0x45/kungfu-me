# KungFu Montenegro (`kungfu-me`)

**A retro-inspired 16-bit martial arts arcade game across Montenegro — built in Python and Pygame.**

![Jadran Coast Duel](docs/screenshots/screen_jadran_duel.png)

*In-engine capture from v1.1.2.*

## About this project

KungFu Montenegro began as a personal experiment in software development with generative AI (GenAI), drawing inspiration from the classic 8-bit home computer and 16-bit arcade martial arts games I enjoyed growing up. The goal was to explore how easily and rapidly an iterative human–AI workflow could produce a complete, playable retro fighting game compared to traditional development. Human direction, playtesting, design choices and iterative review shaped the result alongside AI-assisted coding, 16-bit visual asset creation, testing and documentation.

The development process involved hands-on experimentation with Google's Gemini across game design, Python/Pygame engineering, stage backdrops, fighter/referee sprite sheets, splash artwork, `pytest` verification and documentation.

The project is shared as both a game and an educational exploration of 2D arcade combat mechanics, sprite sheet slicing and recoloring, procedural retro audio synthesis and desktop packaging. It is an independent project, not a remake using any original game's assets, and is not affiliated with any commercial game franchise.

## Features

- Eight Montenegrin arenas: Jadran Coast, Skadar Lake, Durmitor, Podgorica City Kvart, Kotor Bay, Ulcinj Coast, Lovćen & Cetinje, and Prokletije & Komovi.
- Looping Montenegro Tour with escalating AI speed/aggression and belt promotions (`WHITE` → `YELLOW` → `GREEN` → `BLUE` → `PURPLE` → `BROWN` → `RED` → `BLACK BELT` → `DAN` ranks).
- Classic half-point (`0.5`) and full-point (`1.0`) scoring to `3.0` points with an animated referee in traditional Montenegrin attire.
- Selectable male (`LEE`) and female (`JELENA`) fighters (`[G]`), five outfits (`[C]`), 8-way arcade moves, acrobatics and simultaneous strike clash parries.
- Game modes: `1P MONTENEGRO TOUR`, `1P SINGLE DUEL` (White / Brown / Black Belt), `2P LOCAL DUEL` (keyboard or USB/Bluetooth gamepads), `BONUS ROUND: BALL DEFLECT`, and `PRACTICE / INTERACTIVE TUTORIAL`.
- Persistent local high scores (`~/.local/share/kungfu-me/highscores.json`), immediate startup splash screen, pre-baked sprite cache and lazy arena loading.

**Release status: v1.1.2.** Linux Mint is the primary development and playtest platform. macOS and Windows source instructions are provided below, though native execution has not yet been verified on those platforms.

## Quick start

Download the source from the [Releases page](https://github.com/tp0x45/kungfu-me/releases) or clone the repository:

```bash
git clone https://github.com/tp0x45/kungfu-me.git
cd kungfu-me
```

### From source

Install Python **3.12 recommended** (requires 3.10 or later). Open a terminal in the directory containing `main.py`. No compiler or PyInstaller is needed to play from source if a Pygame wheel or OS package is available.

### Linux (Ubuntu / Mint / Debian)

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

To build and install a local Linux desktop shortcut with an application icon:

```bash
./build.sh
./install_desktop.sh
```

### macOS (Intel or Apple silicon)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

### Windows (PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

## Play

Select a mode with Up/Down, cycle arenas with Left/Right, toggle fighter/outfit with `G`/`C`, and press Enter to start.

| Key | Action |
|---|---|
| Arrows / `W A S D` | Move, crouch/low guard, jump & somersault flip (P1 / P2) |
| `Space` or `Z` / `F` | Fire / Punch (8-way directional strikes, P1 / P2) |
| `X` / `G` | Kick / Sweep (P1 / P2) |
| `G` / `C` (Menu) | Toggle P1 fighter (`LEE [M]` / `JELENA [F]`) / Cycle 5 outfits |
| `B` | Cycle arena |
| `F1` / `F2` | Move list & pause / Hitbox & hurtbox overlay |
| `M` / `R` | Audio mode (`SFX + MUSIC` / `SFX ONLY` / `MUTED`) / Resolution |
| `T` / `N` (Practice) | Toggle guided tutorial / Next drill |
| `Esc` | Return to menu / Quit |

[Full controls, move list and mode guide](MANUAL.md).

## Screenshots

| Durmitor Tournament Stage | Local 2P Duel — Podgorica City Kvart |
|---|---|
| ![Durmitor Tournament Stage](docs/screenshots/screen_durmitor_tour.png) | ![Local 2P Duel in City Kvart](docs/screenshots/screen_citi_kvart_local.png) |

*v1.1.2 in-engine captures rendered at 1280×720.*

## Documentation and development

| Guide | Purpose |
|---|---|
| [Manual](MANUAL.md) | Controls, 8-way move list, referee calls and game modes |
| [Context & Architecture](CONTEXT.md) | System architecture, sprite pipeline, physics and frame data |
| [Changelog](CHANGELOG.md) | Release history and notable changes |

Run the local test suite:

```bash
source .venv/bin/activate
pytest -v
```

The v1.1.2 automated test suite covers calibrated combat hitboxes, strike clashes, guard rules, referee calls, bonus deflection, practice drills, sprite banks, belt difficulty scaling, looping Tour cycles and high-score persistence in headless mode.

## Roadmap

- **Stage-Specific Fighters & Attire:** Dedicated male and female characters per Montenegrin stage, featuring distinct martial arts outfits and regional traditional attire.
- **Expanded AI Tactics:** Anti-air counters and adaptive guard against repeated moves on higher belt cycles.

## License and credits

Original project code and documentation: [MIT License](LICENSE). Classic 8-bit and 16-bit martial arts games are design inspirations only; no original game assets are included and no affiliation or endorsement is implied. Pygame and its dependencies have their own licenses. Source distribution is the default; native desktop builds are experimental until tested on each target system.

This software, including any pre-built executables, is provided "as is", without warranty of any kind, as specified in the [MIT License](LICENSE).
