# Changelog — KungFu Montenegro (`kungfu-me`)

All notable changes to this project will be documented in this file.

## [0.9.6] - 2026-12-05
### Added
- Restored embedded sliced pose image links (`docs/sliced_poses/pose_00.png` .. `pose_05.png`) in `README.md` and `MANUAL.md`.
- Updated `README.md` and `MANUAL.md` with full controls, game modes, referee scoring, and sprite sheet calibration details.

### Fixed
- **Connected-Component Pose Segmentation (`sprites.py`):** Segmented poses directly by connected foreground components after flood-fill background removal instead of fixed horizontal bands, eliminating neighbor bleed on poses 01, 02, 03, and 04 and keeping full limbs intact.
