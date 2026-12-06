# Changelog — KungFu Montenegro (`kungfu-me`)

## [1.0.0] - 2026-12-06
### Added
- **Dedicated Female Fighter Sprite Bank (`sprites.py`):** Added support for `assets/sprites/fighter_f1.png` when `gender == "F"` (JELENA and female rivals), with disk caching in `.sprite_cache/` and safe fallback to `fighter_p1.png`.
- **Full 8-Stage Montenegro Tour (`config.py`, `main.py`):** Expanded `TOUR_LADDER` across all 8 arenas (`Jadran`, `Skadar`, `Durmitor`, `City Kvart`, `Kotor`, `Ulcinj`, `Lovćen`, `Prokletije`) with 8 diverse male/female rivals and bonus rounds.
- **Release Documentation Split (`README.md`, `MANUAL.md`, `CONTEXT.md`):** Streamlined `README.md` (short overview + 2 screenshots), expanded `MANUAL.md` (player guide + screenshots), and focused `CONTEXT.md` on system architecture and diagrams.
- **Automated Tests (`tests/test_combat.py`):** Added tests for the 8-stage tour ladder and female sprite bank selection.

## [0.9.10] - 2026-12-06
### Added
- 4 new Montenegrin arenas (`KOTOR`, `ULCINJ`, `LOVCEN`, `PROKLETIJE`), diverse rival profiles, P1 character toggle (`[G]`), and wrapped Practice HUD.

## [0.9.9] - 2026-12-06
### Added
- Interactive `PRACTICE` mode integration and `.sprite_cache/` disk caching.

## [0.9.8] - 2026-12-06
### Added
- Traditional Montenegrin attire referee sprite bank (`referee.png`) and reconstruction blueprint.
