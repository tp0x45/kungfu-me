# Pilot & Fighter Manual — KungFu Montenegro (`v0.9.7`)

## 1. Game Modes
* **1P vs CPU** — Single-player match against an AI opponent with P2/AI warm auburn-brown hair and beard styling, white gi, red belt, and selectable suit colors.
* **TOUR** — Multi-stage belt progression across Montenegrin arenas (`WHITE BELT` → `BROWN BELT` → `BLACK BELT`) with an IK+-style ball deflection **Bonus Round**.
* **2P LOCAL** — Two-player local head-to-head duel on one machine via keyboard or gamepads.

## 2. Controls
* **Move / Crouch / Jump / Flip:** Arrow keys (`Up`, `Down`, `Left`, `Right`) or connected gamepad.
* **Punch:** `Space` (combines with `Up` + forward for rising diagonal punch, or `Down` for low lunge punch).
* **Kick:** `X` (side kick, high roundhouse kick, low sweep when crouching, or reverse back kick).
* **Cycle Fighter Outfit:** `C`
* **Hitbox / Hurtbox Debug Overlay:** `F2`
* **Audio Mode Toggle (`SFX + MUSIC` / `SFX ONLY` / `MUTED`):** `M`
* **Pause / Menu:** `P` or `Esc`

## 3. Scoring & Referee Calls
* **Half Point (`0.5` pts):** Quick jab and low lunge punch.
* **Full Point (`1.0` pt):** Dragon palm, rising diagonal punch, kicks, and sweeps.
* **Round Win:** First fighter to `3.0` points (or the leader when the `60s` round timer expires).

## 4. Visual & Technical Reference
* **Gameplay Screenshots:**
  * ![Jadran Coast Duel](docs/screenshots/screen_jadran_duel.png)
  * ![Durmitor Tour Mode](docs/screenshots/screen_durmitor_tour.png)
  * ![Podgorica City Kvart Night](docs/screenshots/screen_city_kvart_local.png)
* **Architecture & Pipeline Diagrams:**
  * ![System Architecture](docs/diagrams/architecture.png)
  * ![Sprite Animation Concept](docs/diagrams/sprite_animation_concept.png)
  * ![Audio Pipeline](docs/diagrams/audio_pipeline.png)
* **Sliced Poses (`docs/sliced_poses/`):**
  * ![Stance](docs/sliced_poses/pose_00.png) ![Punch](docs/sliced_poses/pose_01.png) ![Diagonal Punch](docs/sliced_poses/pose_02.png) ![High Kick](docs/sliced_poses/pose_03.png) ![Sweep](docs/sliced_poses/pose_04.png) ![Block](docs/sliced_poses/pose_05.png)
