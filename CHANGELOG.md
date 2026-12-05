# Changelog — KungFu Montenegro (`kungfu-me`)

All notable changes to this project will be documented in this file.

## [0.4.0] - 2026-12-05
### Added
- Native **1280x720 HD** internal arcade resolution (with clean scaling to `1600x900` and `1920x1080`) for crisp fighters and rich Montenegrin stage scenery.
- High-detail articulated 16-bit HD martial artist renderer (`sprites.py`) with 3-phase attack animations (anticipation, extended strike with white motion-blur arc, recovery), anatomical limbs, shaded gi/jumpsuit folds, and fluttering headband/belt physics.
- **IK Diagonal Rising Punch (`Up + Forward + Fire`)** and **Low Lunge Punch (`Down + Forward + Fire`)**, matching classic C64 *International Karate* 8-way + Fire ergonomics.
- **70 ms Diagonal Jump/Somersault Input Buffer** so pressing `Up` slightly before `Left`/`Right` reliably triggers Front Somersaults (`Up + Forward`) and Backflips (`Up + Backward`).
- Live `[F2]` Hitbox/Hurtbox debug visualizer during combat.

### Changed
- Upgraded all four Montenegrin stages (Jadran Coast, Skadar Lake, Durmitor, Podgorica City Kvart) to full `1280x720` resolution with layered atmospheric details, animated gulls, boats, ripples, and street reflections.

## [0.3.0] - 2026-12-05
### Added
- Crisp 2x pixel-art sprites, front/back somersaults, side-switching, reverse back kick, and `Arrows` (P1) / `WASD` (P2) control layout.

## [0.2.0] - 2026-12-05
### Added
- Four Montenegrin arenas and `1P Montenegro Tour` sequential ladder mode.

## [0.1.0] - 2026-12-05
### Added
- Initial playable prototype with point-based combat and procedural NumPy audio.
