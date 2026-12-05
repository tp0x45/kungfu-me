# Changelog — KungFu Montenegro (`kungfu-me`)

All notable changes to this project will be documented in this file.

## [0.9.0] - 2026-12-05
### Added
- **16-Bit Neo-Geo Sprite Sheet Slicer & Palette Recolorer (`sprites.py`):** Automatically discovers and slices `assets/sprites/fighter_p1.*` (or `assets/sprite/fighter_p1.*`) into 6 distinct martial-arts poses (guard stance, straight punch, rising diagonal punch, high kick, low sweep, defensive block), removes white sheet backgrounds cleanly without touching eyes or white gis, scales poses to ~195 px height, flips horizontally for facing/side-switches, and dynamically recolors sprites for Player 2 and `[C]` outfit selection.

## [0.8.0] - 2026-12-05
### Added
- 16-bit Neo-Geo scenic backdrop loader from `assets/stages/` with horizontal parallax and `PyInstaller` `--add-data "assets:assets"` bundling.
- Realistic 1:7 head-to-body athletic proportions and 5-tone shading.
