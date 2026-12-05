# Changelog — KungFu Montenegro (`kungfu-me`)

All notable changes to this project will be documented in this file.

## [0.9.1] - 2026-12-05
### Added
- **Distinct P2 Auburn/Chestnut Hair & Beard Recoloring (`sprites.py`):** Automatically recolors dark hair and jawline/beard pixels on Player 2's sprite sheet poses into warm auburn-brown tones (`(138, 62, 28)` / `(88, 36, 16)`) paired with a crisp white gi and red belt so P2 has a distinct Chuck Norris-inspired look.

### Fixed
- **Aspect-Preserving Scaling & Vertical Ground Alignment (`sprites.py`):** Replaced fixed-height stretching on sliced sprite poses with aspect-ratio-safe fitting and per-pose vertical anchoring (`y_offset`) so crouching sweeps, low kicks, and high diagonal kicks never clip or distort.

## [0.9.0] - 2026-12-05
### Added
- 16-bit Neo-Geo sprite sheet slicer and palette recolorer from `assets/sprite/`.
