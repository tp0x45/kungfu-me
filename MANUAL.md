# KungFu Montenegro (`kungfu-me`) — Player's Manual

## 1. Title Screen & Game Modes

![Title Screen](docs/screenshot_menu.png)

Use **Up / Down** (or `W` / `S`) to select a mode, **Left / Right** (or `A` / `D`) to preview any of the four Montenegrin arenas, **`[C]`** to cycle your fighter's outfit (*Dragon Yellow*, *Classic White Gi*, *Adriatic Blue Gi*, *Shadow Black*), and **Enter** / **Space** / **Gamepad Start** to begin:

1. **1P Montenegro Tour (4 Stages + Bonus):** Battle across **Jadran Coast**, **Skadar Lake**, **Durmitor**, and **Podgorica City Kvart**, advancing from **White Belt** to **Green**, **Brown**, and **Black Belt**, with **IK+ Ball Deflection Bonus Rounds** between stages.
2. **1P Single Duel - White Belt:** Entry-level AI (`0.40s` reaction) for practicing spacing, diagonal punches, and somersaults.
3. **1P Single Duel - Brown Belt:** Balanced AI (`0.23s` reaction) with active high/low defense.
4. **1P Single Duel - Black Belt:** Fast counter-fighting AI (`0.13s` reaction) that punishes openings.
5. **2P Local Duel (Arrows/Pad vs WASD/Pad):** Two players duel side-by-side on keyboard and/or USB gamepads.
6. **Bonus Round: IK+ Ball Deflect:** Jump directly into the 25-second ball-deflection reflex challenge.

---

## 2. Controls (Keyboard & USB/Bluetooth Gamepad)

### Player 1 (Primary Controls — Keyboard or Gamepad 1)
| Action | Keyboard | Gamepad 1 |
| :--- | :--- | :--- |
| Move Left / Right | `Left` / `Right` Arrows | D-Pad / Left Stick |
| Jump / Somersaults | `Up` Arrow (`Up + Fwd` = Front Flip, `Up + Back` = Backflip) | D-Pad / Stick Up |
| Crouch / Low Guard | `Down` Arrow | D-Pad / Stick Down |
| Fire (8-Way IK Attacks) | `Space` or `Z` | Button `A` / `X` (0 / 2) |
| Kick Shortcut | `X` | Button `B` / `Y` (1 / 3) |

### Player 2 (Local 2P Controls — Keyboard or Gamepad 2)
| Action | Keyboard | Gamepad 2 |
| :--- | :--- | :--- |
| Move Left / Right | `A` / `D` | D-Pad / Left Stick |
| Jump / Somersaults | `W` (`W + Fwd` = Front Flip, `W + Back` = Backflip) | D-Pad / Stick Up |
| Crouch / Low Guard | `S` | D-Pad / Stick Down |
| Fire (8-Way IK Attacks) | `F` | Button `A` / `X` (0 / 2) |
| Kick Shortcut | `G` | Button `B` / `Y` (1 / 3) |

### System Hotkeys
- **`C`** (on Title Screen): Cycle Player 1 fighter outfit colors
- **`B`**: Switch Montenegrin arena live (`Jadran Coast` -> `Skadar Lake` -> `Durmitor` -> `City Kvart PG`)
- **`M`**: Cycle audio state (`SFX + MUSIC` -> `SFX ONLY` -> `MUTED`)
- **`R`**: Cycle window resolution (`1280x720`, `1600x900`, `1920x1080`)
- **`F1`**: Toggle in-game pause & move guide overlay
- **`F2`**: Toggle live Hitbox / Hurtbox debug overlay
- **`ESC`**: Return to main menu (or quit from main menu)

---

## 3. Complete IK 8-Way Move List & Conceptual Combat Model

![Conceptual Combat Diagram](docs/conceptual_combat_diagram.png)

All directional inputs are relative to your facing direction (**Forward** = toward opponent, **Back** = away from opponent):

| Input | Move | Points | Knockdown | Tactical Role |
| :--- | :--- | :---: | :---: | :--- |
| `Fire` (`Space`/`Z`/`F`/Pad) | **Quick Jab** | `0.5` | No | Fast close-range interrupt (`60 ms` startup). |
| `Forward + Fire` | **Dragon Palm** | `1.0` | No | Mid-range heavy strike with strong pushback. |
| `Up + Forward + Fire` | **Rising Diagonal Punch** | `1.0` | Yes | Classic IK diagonal uppercut into the chin or mid-air! |
| `Back + Fire` or `Back + Kick` | **Reverse Back Kick** | `1.0` | Yes | Strikes behind you if the opponent jumped/walked past! |
| `Down + Fire` | **Low Lunge Punch** | `0.5` | No | Ducks under high kicks while countering low. |
| `Kick` (`X`/`G`/Pad) | **Side Kick** | `1.0` | No | Long-reach mid-level kick for controlling distance. |
| `Forward + Kick` | **Roundhouse Head Kick** | `1.0` | Yes | High-reaching kick that floors the opponent. |
| `Down + Kick` | **Low Foot Sweep** | `1.0` | Yes | Sweeps standing opponents off their feet. |
| `Air + Fire` or `Air + Kick` | **Flying Kick** | `1.0` | Yes | Aerial strike that clears low sweeps. |
| `Up + Forward` (no button) | **Front Somersault** | — | — | Vaults over the opponent and switches sides! |
| `Up + Back` (no button) | **Backflip** | — | — | Rapid acrobatic retreat out of danger. |

---

## 4. Strike Clashes, IK+ Bonus Round & Referee Rules

![Bonus Round](docs/screenshot_bonus.png)

- **Simultaneous Strike Clash:** If both fighters strike each other at the exact same moment, the attacks parry in mid-air with sparks, metallic *CLASH!* audio, and mutual pushback without awarding points.
- **Montenegrin Referee:** Stands in the background center, follows the duel, and raises his arm to award **Half Point (`0.5`)** or **Full Point (`1.0`)** calls.
- **IK+ Ball Deflection Bonus Round:** Green jade spheres fly at **head height**; golden wooden spheres fly at **shin height**. Hold **Left** or **Right** to face and deflect high balls, and **Down + Left** or **Down + Right** to crouch-deflect low balls.
