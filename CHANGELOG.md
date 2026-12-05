# Changelog — KungFu Montenegro (`kungfu-me`)

All notable changes to this project will be documented in this file.

## [0.6.0] - 2026-12-05
### Added
- **Standalone Linux Build & Desktop Installer:** Added `build.sh` (`PyInstaller --onefile`) and `install_desktop.sh` to install `kungfu-me` into `~/.local/bin` with a generated `256x256` application icon and `.desktop` launcher for Linux Mint.
- **Conceptual Combat & Frame-Timing Diagram:** Added `docs/conceptual_combat_diagram.png` generated via `generate_docs_assets.py` illustrating the IK 8-way + Fire control model, startup/active/recovery frame windows, and high/low guard zones.

### Changed
- **More Realistic Articulated HD Fighters (`sprites.py`):** Upgraded limb anatomy with tapered thigh/calf and upper-arm/forearm geometry, 4-tone cel-shading, gi folds, sculpted jawline/nose/ear/brow facial profile, detailed martial-arts footwear, and richer Montenegrin folk-costume embroidery on the Referee.
- **Enhanced 1280x720 Montenegrin Backdrops (`renderer.py`):** Added multi-band atmospheric sky scattering, mountain water reflections on Jadran, Skadar Lake, and Crno Jezero, architectural facade depth in Podgorica City Kvart, and warm lantern/headlight bloom.
- **Richer 16-Bit FM + Karplus-Strong Audio (`audio.py`):** Upgraded sound synthesis with layered sub-bass + foley body impacts, dual-formant *kiai* shouts, metallic FM gong harmonics, and a 7/8 Balkan-pentatonic bass + plucked lead groove.
- **Updated Documentation (`CONTEXT.md`, `README.md`, `MANUAL.md`):** Synchronized architecture specs, build instructions, and conceptual diagrams.

## [0.5.0] - 2026-12-05
### Added
- Montenegrin folk-costume Referee, *IK+* Ball Deflection Bonus Round (`bonus.py`), and Tour belt rank progression.

## [0.4.0] - 2026-12-05
### Added
- Native `1280x720` HD resolution, 3-phase articulated limb kinematics, Rising Diagonal Punch, and 75 ms diagonal input buffer.
