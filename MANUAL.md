# Pilot & Fighter Manual — KungFu Montenegro (`v0.9.6`)

## 1. Game Modes & Navigation
* **Main Menu:** Navigate options with `Up` / `Down` (or `W` / `S`) and confirm with `Enter` / `Space`.
* **1P vs CPU:** Single duel against an AI opponent at your chosen difficulty (`WHITE BELT`, `BROWN BELT`, `BLACK BELT`).
* **TOUR:** Multi-stage belt ladder across Montenegrin arenas with a **Bonus Round** deflection challenge.
* **2P LOCAL:** Two-player head-to-head duel on the same keyboard or with gamepads.

## 2. Controls
* **Move Left / Right:** `Left` / `Right` arrow keys (or `A` / `D`)
* **Crouch / Low Guard:** `Down` arrow (or `S`)
* **Jump / Flip:** `Up` arrow (or `W`), including directional jumps and flips
* **Punch (`JAB` / `DIAG_PUNCH` / `LOW_PUNCH`):** `Space` (combine with `Up` + forward for rising diagonal punch, or `Down` for low punch)
* **Kick (`SIDE_KICK` / `HIGH_KICK` / `SWEEP` / `BACK_KICK`):** `X` (combine with `Down` for low sweep or backward direction for reverse back kick)
* **Block:** Hold back away from opponent or press dedicated block/guard input
* **Cycle Fighter Outfit:** `C`
* **Hitbox / Hurtbox Debug Overlay:** `F2`
* **Audio Mode Cycle (`SFX + MUSIC` / `SFX ONLY` / `MUTED`):** `M`
* **Pause / Help:** `P` or `Esc`

## 3. Scoring & Referee Calls
* Strikes award **0.5 points** (half-point techniques such as quick jab or low lunge punch) or **1.0 point** (full-point techniques such as palm strike, rising diagonal punch, kicks, and sweeps).
* First fighter to reach **3.0 points** wins the round/match, or the fighter ahead when the round timer expires wins on points.
* During the **Bonus Round**, deflect incoming balls (`bonus.py`) before the timer runs out to earn bonus points.

## 4. Sprite Sheet Calibration (`assets/sprites/fighter_p1.png`)
* Pose indices `0..5` map to **Stance (`0`)**, **Punch (`1`)**, **Diagonal Punch (`2`)**, **High Kick (`3`)**, **Sweep (`4`)**, and **Block (`5`)**.
* `sprites.py` removes outer light background pixels via flood-fill and extracts each pose as a connected foreground component so extended limbs stay complete without neighboring fragments bleeding in.
* Use `python slice_preview.py` to inspect sliced poses under `docs/sliced_poses/` and verify alignment in-game with `F2`.

### Visual Pose Reference
* **Stance (`#00`):** ![Stance](docs/sliced_poses/pose_00.png)
* **Punch (`#01`):** ![Punch](docs/sliced_poses/pose_01.png)
* **Diagonal Punch (`#02`):** ![Diagonal Punch](docs/sliced_poses/pose_02.png)
* **High Kick (`#03`):** ![High Kick](docs/sliced_poses/pose_03.png)
* **Sweep (`#04`):** ![Sweep](docs/sliced_poses/pose_04.png)
* **Block (`#05`):** ![Block](docs/sliced_poses/pose_05.png)
