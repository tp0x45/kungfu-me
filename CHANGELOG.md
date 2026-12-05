# Changelog — KungFu Montenegro (`kungfu-me`)

All notable changes to this project will be documented in this file.

## [0.8.0] - 2026-12-05
### Added
- **16-Bit Neo-Geo Scenic Backdrop Loader (`renderer.py`):** Automatically loads high-detail pixel-art backgrounds from `assets/stages/` (`stage_1_jadran`, `stage_2_skadar`, `stage_3_durmitor`, `stage_4_city_kvart` in `.png` or `.jpg`/`.jpeg`) with smooth horizontal camera parallax and automatic procedural fallback.
- **PyInstaller Bundle Resource Resolver (`config.py`, `build.sh`):** Bundles `assets/` inside the standalone Linux binary via `--add-data "assets:assets"` and resolves paths via `sys._MEIPASS`.

### Changed
- **Realistic Anatomical Proportions & 5-Tone Shading (`sprites.py`):** Upgraded fighters to realistic 1:7 head-to-body proportions (~185 px tall in 1280x720 HD), defined pectoral/abdominal shading, tapered deltoid/bicep/forearm and thigh/calf musculature, detailed martial-arts footwear, and refined Montenegrin folk-costume Referee proportions.

## [0.7.0] - 2026-12-05
### Added
- USB / Bluetooth Gamepad support (`gamepad.py`), simultaneous Strike Clash parries, and `[C]` selectable fighter outfits.

## [0.6.0] - 2026-12-05
### Added
- Linux Mint `build.sh` & `install_desktop.sh`, Karplus-Strong plucked synth voice, and conceptual combat diagram.
