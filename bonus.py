"""
IK+ style Ball Deflection Bonus Round for KungFu Montenegro.
Incoming wooden/jade spheres fly toward the fighter from both left and right
at High (head/chest) or Low (shin/knee) trajectory. The player deflects them
by facing the ball and holding High Guard (Left/Right) or Low Guard (Down + Left/Right).
"""

from __future__ import annotations

import math
import random
import pygame

from config import BASE_WIDTH, BONUS_ROUND_SECONDS, FLOOR_Y, PALETTE
from fighter import Fighter


class IncomingBall:
    def __init__(self, side: int, high: bool, speed: float) -> None:
        # side: -1 = spawns on left moving right, 1 = spawns on right moving left
        self.side = side
        self.high = high
        self.x = 60.0 if side == -1 else float(BASE_WIDTH - 60)
        self.y = float(FLOOR_Y - (112 if high else 48))
        self.vx = speed if side == -1 else -speed
        self.vy = -60.0
        self.radius = 15
        self.deflected = False
        self.active = True

    def update(self, dt: float) -> None:
        self.x += self.vx * dt
        if self.deflected:
            self.vy += 980.0 * dt
            self.y += self.vy * dt
        else:
            # Gentle sinusoidal arc toward fighter
            self.y += math.sin(self.x * 0.018) * 35.0 * dt

        if self.x < -40 or self.x > BASE_WIDTH + 40 or self.y > BASE_HEIGHT_LIMIT:
            self.active = False


BASE_HEIGHT_LIMIT = 760


class BonusBallChallenge:
    """Manages the IK+ Ball Deflection bonus round."""

    def __init__(self) -> None:
        self.timer = BONUS_ROUND_SECONDS
        self.spawn_timer = 0.8
        self.deflected_count = 0
        self.missed_count = 0
        self.balls: list[IncomingBall] = []
        self.rng = random.Random(2026)

    def reset(self) -> None:
        self.timer = BONUS_ROUND_SECONDS
        self.spawn_timer = 0.65
        self.deflected_count = 0
        self.missed_count = 0
        self.balls.clear()

    def update(
        self, dt: float, fighter: Fighter, controls: dict[str, bool]
    ) -> list[tuple[str, float, float]]:
        """
        Update bonus round state and return list of events:
        ('DEFLECTED', x, y) or ('HIT', x, y).
        """
        events: list[tuple[str, float, float]] = []
        self.timer = max(0.0, self.timer - dt)

        # Update fighter facing & guard stance directly from directional inputs
        left = controls.get("left", False)
        right = controls.get("right", False)
        down = controls.get("down", False)

        if left:
            fighter.facing = -1
        elif right:
            fighter.facing = 1

        if down:
            fighter.state = "CROUCH"
        elif left or right:
            fighter.state = "BLOCK"
        else:
            fighter.state = "IDLE"

        # Spawn balls with escalating speed
        self.spawn_timer -= dt
        if self.spawn_timer <= 0 and self.timer > 1.2:
            elapsed_ratio = 1.0 - (self.timer / BONUS_ROUND_SECONDS)
            interval = max(0.52, 1.18 - elapsed_ratio * 0.55)
            self.spawn_timer = interval
            side = self.rng.choice([-1, 1])
            high = self.rng.choice([True, False])
            speed = 430.0 + elapsed_ratio * 240.0
            self.balls.append(IncomingBall(side=side, high=high, speed=speed))

        # Check collisions with fighter guard zone
        for ball in self.balls:
            ball.update(dt)
            if not ball.active or ball.deflected:
                continue

            dx = ball.x - fighter.x
            if abs(dx) <= 58:
                facing_ball = (dx < 0 and fighter.facing == -1) or (
                    dx > 0 and fighter.facing == 1
                )
                height_ok = (
                    (not ball.high and fighter.state == "CROUCH")
                    or (ball.high and fighter.state in ("BLOCK", "IDLE"))
                )
                if facing_ball and height_ok:
                    ball.deflected = True
                    ball.vx = -ball.vx * 1.15
                    ball.vy = -340.0
                    self.deflected_count += 1
                    fighter.state = "BLOCK"
                    events.append(("DEFLECTED", ball.x, ball.y))
                elif abs(dx) <= 22:
                    ball.active = False
                    self.missed_count += 1
                    fighter.state = "HITSTUN"
                    events.append(("HIT", ball.x, ball.y))

        self.balls = [b for b in self.balls if b.active]
        return events

    def draw_balls(self, surf: pygame.Surface) -> None:
        for b in self.balls:
            cx, cy = int(b.x), int(b.y)
            r = b.radius
            # Crisp shaded jade/wooden sphere with dark outline
            pygame.draw.circle(surf, PALETTE["outline"], (cx, cy), r + 2)
            base_col = (52, 188, 128) if b.high else (218, 148, 54)
            shade_col = (26, 118, 78) if b.high else (142, 86, 26)
            pygame.draw.circle(surf, shade_col, (cx, cy), r)
            pygame.draw.circle(surf, base_col, (cx - 2, cy - 2), r - 3)
            pygame.draw.circle(surf, (245, 255, 245), (cx - 5, cy - 5), 4)
