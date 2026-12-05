# Changelog — KungFu Montenegro (`kungfu-me`)

All notable changes to this project will be documented in this file.

## [0.7.0] - 2026-12-05
### Added
- **USB / Bluetooth Gamepad Support (`gamepad.py`):** Hot-plug `pygame.joystick` manager supporting up to two gamepads (D-pad or left analog stick + Fire/Kick buttons) alongside keyboard controls and menu navigation.
- **Simultaneous Strike Clash / Parry (`main.py`, `audio.py`):** When both fighters' active hitboxes collide in the same frame window, both strikes deflect off each other with a metallic `CLASH!` ring, hit-stop, sparks, and mutual recoil without awarding points.
- **Fighter Outfit / Gi Selector (`[C]` in Menu):** Cycle Player 1's martial-arts attire before a match between *Dragon Yellow*, *Traditional White Gi*, *Adriatic Blue Gi*, and *Shadow Black*.

### Fixed
- Initialized `pygame` and `pygame.font` prior to rendering icons/diagrams in `generate_docs_assets.py`.
- Updated combat tests in `tests/test_combat.py` so defender movement state accurately tests unguarded strikes alongside neutral/retreat guard tests.

## [0.6.0] - 2026-12-05
### Added
- Standalone Linux packaging (`build.sh` and `install_desktop.sh`), tapered 4-tone cel-shaded fighters, water reflections, Karplus-Strong plucked synth voice, and conceptual combat diagram.

## [0.5.0] - 2026-12-05
### Added
- Montenegrin folk-costume Referee, *IK+* Ball Deflection Bonus Round (`bonus.py`), and Tour belt rank progression.
