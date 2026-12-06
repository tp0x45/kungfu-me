# Changelog — KungFu Montenegro (`kungfu-me`)

All notable changes to this project will be documented in this file.

## [0.9.7] - 2026-12-06
### Added
- Updated `CONTEXT.md`, `README.md`, `MANUAL.md`, `config.py`, and `sprites.py` to version `0.9.7`.
- Added embedded architecture, sprite animation/recoloring concept, and audio pipeline diagrams (`docs/diagrams/architecture.png`, `docs/diagrams/sprite_animation_concept.png`, `docs/diagrams/audio_pipeline.png`) alongside gameplay screenshots (`docs/screenshots/`) and sliced poses (`docs/sliced_poses/`).

## [0.9.6] - 2026-12-05
### Fixed
- Connected-component pose segmentation (`sprites.py`) eliminating neighbor bleed on poses 01, 02, 03, and 04 while keeping full extended limbs intact.
