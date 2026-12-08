# Fighter's Manual — KungFu Montenegro (`v1.1.0`)

## 1. Game Modes & Tour Belt Cycles
* **1P MONTENEGRO TOUR (8 STAGES + BELT CYCLES):** Battle across all 8 Montenegrin arenas (`Jadran` -> `Skadar` -> `Durmitor` -> `City Kvart` -> `Kotor` -> `Ulcinj` -> `Lovćen` -> `Prokletije`) with IK+-style ball-deflection bonus rounds.
  * Every completed 8-arena cycle promotes your rank (`WHITE BELT` -> `YELLOW` -> `GREEN` -> `BLUE` -> `PURPLE` -> `BROWN` -> `RED` -> `BLACK BELT` -> `DAN` ranks) and launches the next cycle with faster, sharper AI opponents and higher point multipliers.
  * Your top score, highest cycle, and belt rank are saved automatically in `~/.local/share/kungfu-me/highscores.json`.
* **1P SINGLE DUEL:** Pick **White**, **Brown**, or **Black Belt** difficulty and fight on any of the 8 arenas.
* **2P LOCAL DUEL:** Two-player versus match on keyboard or USB/Bluetooth gamepads.
* **PRACTICE / INTERACTIVE TUTORIAL:** Master all 8 core drills against a training dummy without round timers or point limits. Press **`[T]`** to toggle between guided tutorial and free sparring, or **`[N]`** to skip to the next drill.

![Jadran Coast Duel](docs/screenshots/screen_jadran_duel.png)

## 2. Controls & Shortcuts
| Action | Player 1 (Keyboard / Pad 1) | Player 2 (Keyboard / Pad 2) |
| :--- | :--- | :--- |
| Move Left / Right | `Left` / `Right` Arrows | `A` / `D` |
| Crouch / Low Guard | `Down` Arrow | `S` |
| Jump / Somersault Flip | `Up` (+ Left/Right) | `W` (+ A/D) |
| Fire / Punch | `Space` or `Z` | `F` |
| Kick | `X` | `G` |

* **Menu Shortcuts:** `[G]` Toggle P1 Fighter (`LEE [M]` / `JELENA [F]`) | `[C]` Cycle 5 Outfits | `Left`/`Right` Select Arena
* **In-Match Shortcuts:** `[B]` Cycle Arena | `[F1]` Move List & Pause | `[F2]` Hitbox/Hurtbox Overlay | `[M]` Audio Mode | `[R]` Resolution | `[Esc]` Menu

## 3. IK 8-Way Move List & Scoring
* **Quick Jab (`Fire`):** Fast `0.5` pt strike (`+100` pts x cycle).
* **Low Lunge Punch (`Down + Fire`):** Low `0.5` pt strike (must be crouch-blocked).
* **Dragon Palm (`Forward + Fire`):** Heavy `1.0` pt palm strike (`+250` pts x cycle).
* **Rising Diagonal Punch (`Up + Forward + Fire`):** Heavy `1.0` pt knockdown uppercut.
* **Side Kick (`Kick`):** Mid-range `1.0` pt kick.
* **Roundhouse Head Kick (`Forward + Kick`):** High `1.0` pt knockdown kick.
* **Low Foot Sweep (`Down + Kick`):** Low `1.0` pt knockdown sweep.
* **Reverse Back Kick (`Back + Fire` or `Back + Kick`):** `1.0` pt strike that hits an opponent behind you.
* **Flying Kick (`Air + Fire/Kick`):** Aerial `1.0` pt knockdown kick.

![Durmitor Tour Mode](docs/screenshots/screen_durmitor_tour.png)

## 4. Referee Calls & Bonus Round
* **Half Point (`0.5` pts):** Referee signals with a 45-degree raised arm; match continues.
* **Full Point (`1.0` pt):** Referee raises arm high overhead, pauses briefly, and resets fighters to center. First to **`3.0` points** wins.
* **Bonus Round (Ball Deflect):** Hold `Left`/`Right` for high guard or `Down + Left/Right` for low guard to deflect incoming balls (`+150` pts x cycle per ball).

![Local 2P Duel in City Kvart](docs/screenshots/screen_citi_kvart_local.png)
