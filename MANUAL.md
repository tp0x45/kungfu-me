# KungFu Montenegro (`kungfu-me`) — Player's Manual

## 1. Title Screen & Game Modes

![Title Screen](docs/screenshot_menu.png)

Use **Up / Down** (or `W` / `S`) to select a mode, **Left / Right** (or `A` / `D`) to preview any of the four Montenegrin arenas, and **Enter** or **Space** to begin:

1. **1P Montenegro Tour (4 Stages):** Battle sequentially across **Jadran Coast**, **Skadar Lake**, **Durmitor**, and **Podgorica City Kvart**.
2. **1P Single Duel - White Belt:** Entry-level AI (`0.40s` reaction) for practicing spacing, diagonal punches, and somersaults.
3. **1P Single Duel - Brown Belt:** Balanced AI (`0.23s` reaction) with active high/low defense.
4. **1P Single Duel - Black Belt:** Fast counter-fighting AI (`0.13s` reaction) that punishes openings.
5. **2P Local Duel (Arrows vs WASD):** Two players duel side-by-side on the same keyboard.

---

## 2. Controls

### Player 1 (Yellow Jumpsuit — Primary Controls)
| Action | Key |
| :--- | :--- |
| Move Left / Right | `Left` / `Right` Arrows |
| Jump / Somersaults | `Up` Arrow (`Up + Fwd` = Front Flip, `Up + Back` = Backflip) |
| Crouch / Low Guard | `Down` Arrow |
| Fire (8-Way IK Attacks) | `Space` or `Z` |
| Kick Shortcut | `X` |

### Player 2 (White/Red Gi — Local 2P Controls)
| Action | Key |
| :--- | :--- |
| Move Left / Right | `A` / `D` |
| Jump / Somersaults | `W` (`W + Fwd` = Front Flip, `W + Back` = Backflip) |
| Crouch / Low Guard | `S` |
| Fire (8-Way IK Attacks) | `F` |
| Kick Shortcut | `G` |

### System Hotkeys
- **`B`**: Switch Montenegrin arena live (`Jadran Coast` -> `Skadar Lake` -> `Durmitor` -> `City Kvart PG`)
- **`M`**: Cycle audio state (`SFX + MUSIC` -> `SFX ONLY` -> `MUTED`)
- **`R`**: Cycle window resolution (`1280x720`, `1600x900`, `1920x1080`)
- **`F1`**: Toggle in-game pause & move guide overlay
- **`F2`**: Toggle live Hitbox / Hurtbox debug overlay
- **`ESC`**: Return to main menu (or quit from main menu)

---

## 3. Complete IK 8-Way Move List & Acrobatics

All directional inputs are relative to your facing direction (**Forward** = toward opponent, **Back** = away from opponent):

| Input | Move | Points | Knockdown | Tactical Role |
| :--- | :--- | :---: | :---: | :--- |
| `Fire` (`Space`/`Z`/`F`) | **Quick Jab** | `0.5` | No | Fast close-range interrupt (`60 ms` startup). |
| `Forward + Fire` | **Dragon Palm** | `1.0` | No | Mid-range heavy strike with strong pushback. |
| `Up + Forward + Fire` | **Rising Diagonal Punch** | `1.0` | Yes | Classic IK diagonal uppercut into the chin or mid-air! |
| `Back + Fire` or `Back + Kick` | **Reverse Back Kick** | `1.0` | Yes | Strikes behind you if the opponent jumped/walked past! |
| `Down + Fire` or `Down+Fwd+Fire` | **Low Lunge Punch** | `0.5` | No | Ducks under high kicks while countering low. |
| `Kick` (`X`/`G`) | **Side Kick** | `1.0` | No | Long-reach mid-level kick for controlling distance. |
| `Forward + Kick` | **Roundhouse Head Kick** | `1.0` | Yes | High-reaching kick that floors the opponent. |
| `Down + Kick` | **Low Foot Sweep** | `1.0` | Yes | Sweeps standing opponents off their feet. |
| `Air + Fire` or `Air + Kick` | **Flying Kick** | `1.0` | Yes | Aerial strike that clears low sweeps. |
| `Up + Forward` (no button) | **Front Somersault** | — | — | Vaults over the opponent and switches sides! |
| `Up + Back` (no button) | **Backflip** | — | — | Rapid acrobatic retreat out of danger. |

---

## 4. Defense, Hitboxes & Scoring Rules

![Hitbox and Hurtbox Geometry](docs/diagram_hitboxes.png)

- **Hitboxes & Hurtboxes:** Press `[F2]` during any match to toggle green vulnerable body boxes (*hurtbox*) and red active striking boxes (*hitbox*).
- **Standing Guard:** Standing neutral (`IDLE`) or stepping back automatically blocks high and mid-level attacks from the front. Attacks from behind after a side-switch cannot be blocked!
- **Low Guard:** Hold **Down** (crouch) to block low sweeps and low punches.
- **Match Victory:** Each bout lasts **60 seconds**. Scoring a **1.0 full point** pauses briefly and resets both fighters. First to **3.0 points** wins.
