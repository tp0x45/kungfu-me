# Changelog — KungFu Montenegro (`kungfu-me`)

All notable changes to this project will be documented in this file.

## [0.9.9] - 2026-12-06
### Added
- **Interactive Practice & Tutorial Mode (`practice.py`):** Added `PracticeSession` and `TUTORIAL_DRILLS` covering basic/directional punches, kicks, sweeps, and flips alongside free dummy sparring.
- **Vectorized Sprite Loading & Recoloring (`sprites.py`):** Replaced per-pixel Python loops with NumPy `pygame.surfarray` array operations and added `preload_sprites()`.
- **Updated Documentation & Version (`config.py`, `CONTEXT.md`, `README.md`, `MANUAL.md`):** Bumped version to `0.9.9` and documented practice mode and faster sprite rendering.

## [0.9.8] - 2026-12-06
### Added
- Traditional Montenegrin attire referee sprite bank (`_RefereeSpriteBank`) and complete AI reconstruction blueprint in `CONTEXT.md`.
