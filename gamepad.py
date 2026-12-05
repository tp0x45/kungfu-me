"""
USB / Bluetooth Gamepad manager for KungFu Montenegro (v0.7.0).
Supports hot-plugging up to 2 controllers (D-pad or left analog stick +
Fire / Kick / Start buttons) merged seamlessly with keyboard controls.
"""

from __future__ import annotations

import pygame


class GamepadManager:
    """Polls connected Pygame joysticks for Player 1 and Player 2."""

    def __init__(self) -> None:
        self.joysticks: list[pygame.joystick.Joystick] = []
        self.refresh()

    def refresh(self) -> int:
        try:
            if not pygame.joystick.get_init():
                pygame.joystick.init()
            self.joysticks = []
            for idx in range(pygame.joystick.get_count()):
                js = pygame.joystick.Joystick(idx)
                if not js.get_init():
                    js.init()
                self.joysticks.append(js)
        except pygame.error:
            self.joysticks = []
        return len(self.joysticks)

    @property
    def count(self) -> int:
        return len(self.joysticks)

    @property
    def status_label(self) -> str:
        if not self.joysticks:
            return "NO PAD"
        if len(self.joysticks) == 1:
            return "1 PAD"
        return f"{len(self.joysticks)} PADS"

    def read_player_controls(self, player_idx: int) -> dict[str, bool]:
        """Return directional & attack state from gamepad player_idx (0 or 1)."""
        out = {
            "left": False,
            "right": False,
            "up": False,
            "down": False,
            "punch": False,
            "kick": False,
        }
        if player_idx >= len(self.joysticks):
            return out

        js = self.joysticks[player_idx]
        try:
            # Left analog stick
            if js.get_numaxes() >= 2:
                ax_x = js.get_axis(0)
                ax_y = js.get_axis(1)
                if ax_x < -0.45:
                    out["left"] = True
                elif ax_x > 0.45:
                    out["right"] = True
                if ax_y < -0.45:
                    out["up"] = True
                elif ax_y > 0.45:
                    out["down"] = True

            # D-Pad hat
            if js.get_numhats() >= 1:
                hx, hy = js.get_hat(0)
                if hx < 0:
                    out["left"] = True
                elif hx > 0:
                    out["right"] = True
                if hy > 0:
                    out["up"] = True
                elif hy < 0:
                    out["down"] = True

            # Standard face buttons: A/X (0 or 2) = Fire, B/Y (1 or 3) = Kick
            n_btn = js.get_numbuttons()
            if n_btn >= 1 and js.get_button(0):
                out["punch"] = True
            if n_btn >= 3 and js.get_button(2):
                out["punch"] = True
            if n_btn >= 2 and js.get_button(1):
                out["kick"] = True
            if n_btn >= 4 and js.get_button(3):
                out["kick"] = True
        except pygame.error:
            pass

        return out
