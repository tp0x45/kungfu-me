# Pilot & Fighter Manual — KungFu Montenegro (`v0.9.9`)

## 1. Game Modes
* **1P vs CPU:** Duel an AI opponent across selectable difficulty belts (`WHITE BELT`, `BROWN BELT`, `BLACK BELT`) and Montenegrin stages.
* **TOUR:** Progress through the 4-stage belt ladder (`BOJAN (BAR)` -> `NIKOLA (ZETA)` -> `VUK (DURMITOR)` -> `MASTER MARKO (PG)`) and clear the ball-deflection **Bonus Round**.
* **2P LOCAL:** Two-player versus duel on keyboard or gamepads.
* **PRACTICE (`practice.py`):** Guided tutorial drills and free dummy training without round point limits (`[T]` toggles tutorial/free sparring, `[N]` advances to the next drill).

## 2. Controls & Shortcuts
* **Move Left / Right:** `Left` / `Right` arrow keys (or gamepad stick/D-pad)
* **Crouch / Low Guard:** `Down` arrow
* **Jump / Directional Flip:** `Up` arrow (combined with left/right)
* **Punch (`JAB`, `DIAG_PUNCH`, `LOW_PUNCH`):** `Space` (with `Up` + forward for rising diagonal punch, or `Down` for low lunge punch)
* **Kick (`SIDE_KICK`, `HIGH_KICK`, `SWEEP`, `BACK_KICK`):** `X` (with `Down` for low sweep, or backward for reverse back kick)
* **Cycle Fighter Outfit:** `C`
* **Hitbox / Hurtbox Debug Overlay:** `F2`
* **Audio Mode (`SFX + MUSIC`, `SFX ONLY`, `MUTED`):** `M`
* **Pause / Menu:** `P` or `Esc`

## 3. Referee Calls & Scoring
* **Half Point (`0.5` pts):** Quick jab and low lunge punch — referee signals with a 45-degree raised arm (`assets/sprites/referee.png` pose 1).
* **Full Point (`1.0` pt) & Match Winner:** Dragon palm, rising diagonal punch, kicks, and sweeps — referee raises arm high overhead (pose 2) or spreads arms on fight/stop calls (pose 3).
* **Victory Condition:** First fighter to reach `3.0` points wins; if time (`60s`) runs out, the higher score wins.

## 4. Visual Reference
* **Screenshots:**
  * ![Jadran Coast Duel](docs/screenshots/screen_jadran_duel.png)
  * ![Durmitor Tour Mode](docs/screenshots/screen_durmitor_tour.png)
  * ![Podgorica City Kvart Night](docs/screenshots/screen_city_kvart_local.png)
* **Diagrams:**
  * ![System Architecture](docs/diagrams/architecture.png)
  * ![Sprite Animation Concept](docs/diagrams/sprite_animation_concept.png)
  * ![Audio Pipeline](docs/diagrams/audio_pipeline.png)
* **Sliced Poses (`docs/sliced_poses/`):**
  * ![Stance](docs/sliced_poses/pose_00.png) ![Punch](docs/sliced_poses/pose_01.png) ![Diagonal Punch](docs/sliced_poses/pose_02.png) ![High Kick](docs/sliced_poses/pose_03.png) ![Sweep](docs/sliced_poses/pose_04.png) ![Block](docs/sliced_poses/pose_05.png)
