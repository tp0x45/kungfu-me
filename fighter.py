"""
Fighter state machine, hitboxes, hurtboxes, 75ms diagonal input buffer,
somersault acrobatics, side-switching, and AI controller for KungFu Montenegro.
"""

from __future__ import annotations

import random
import pygame

from config import (
    ARENA_LEFT,
    ARENA_RIGHT,
    DIFFICULTY_LEVELS,
    FLIP_SPEED,
    FLIP_VELOCITY,
    FLOOR_Y,
    GRAVITY,
    JUMP_BUFFER_WINDOW,
    JUMP_VELOCITY,
    MOVES,
    RETREAT_SPEED,
    WALK_SPEED,
)


class Fighter:
    def __init__(
        self,
        name: str,
        x: float,
        facing: int,
        suit_color: tuple[int, int, int],
        shade_color: tuple[int, int, int],
        highlight_color: tuple[int, int, int],
        stripe_color: tuple[int, int, int],
        belt_color: tuple[int, int, int],
        is_ai: bool = False,
        difficulty: str = "BROWN BELT",
        gender: str = "M",
        hair_style: str = "black",
        body_scale: float = 1.0,
        ai_style: dict[str, float] | None = None,
        cycle: int = 1,
    ) -> None:
        self.name = name
        self.spawn_x = x
        self.spawn_facing = facing
        self.suit_color = suit_color
        self.shade_color = shade_color
        self.highlight_color = highlight_color
        self.stripe_color = stripe_color
        self.belt_color = belt_color
        self.is_ai = is_ai
        self.difficulty = difficulty
        self.gender = gender
        self.hair_style = hair_style
        self.body_scale = body_scale
        self.ai_style = ai_style or {}
        self.cycle = max(1, int(cycle))
        self.cycle = max(1, int(cycle))

        self.score: float = 0.0
        self.wins: int = 0

        self.x: float = x
        self.y: float = float(FLOOR_Y)
        self.vx: float = 0.0
        self.vy: float = 0.0
        self.facing: int = facing

        self.state: str = "IDLE"
        self.state_timer: float = 0.0
        self.current_move: str | None = None
        self.move_has_hit: bool = False
        self.anim_time: float = 0.0

        self.jump_buffer_timer: float = 0.0
        self.flip_dir: int = 0
        self.flip_angle: float = 0.0

        self.ai_timer: float = 0.0
        self.ai_intent: str = "IDLE"


    def apply_profile(
        self,
        name: str | None = None,
        gender: str = "M",
        hair_style: str = "black",
        body_scale: float = 1.0,
        outfit: dict | None = None,
        ai_style: dict[str, float] | None = None,
        cycle: int = 1,
    ) -> None:
        if name is not None:
            self.name = name
        self.gender = gender
        self.hair_style = hair_style
        self.body_scale = body_scale
        self.ai_style = ai_style or {}
        if outfit is not None:
            self.suit_color = outfit["suit"]
            self.shade_color = outfit["shade"]
            self.highlight_color = outfit["highlight"]
            self.stripe_color = outfit["stripe"]
            self.belt_color = outfit["belt"]

    def reset_position(self) -> None:
        self.x = self.spawn_x
        self.y = float(FLOOR_Y)
        self.vx = 0.0
        self.vy = 0.0
        self.facing = self.spawn_facing
        self.state = "IDLE"
        self.state_timer = 0.0
        self.current_move = None
        self.move_has_hit = False
        self.jump_buffer_timer = 0.0
        self.flip_dir = 0
        self.flip_angle = 0.0

    def reset_match(self) -> None:
        self.score = 0.0
        self.reset_position()

    @property
    def on_ground(self) -> bool:
        return self.y >= FLOOR_Y - 0.5 and self.vy >= 0.0

    @property
    def is_crouching(self) -> bool:
        return self.state == "CROUCH" or (
            self.state == "ATTACK" and self.current_move in ("LOW_PUNCH", "SWEEP")
        )

    @property
    def can_act(self) -> bool:
        return self.state in ("IDLE", "WALK", "CROUCH", "JUMP", "FLIP", "BLOCK")

    def get_hurtbox(self) -> pygame.Rect:
        if self.state == "KNOCKDOWN":
            return pygame.Rect(int(self.x - 54), int(self.y - 36), 108, 36)
        if self.is_crouching:
            return pygame.Rect(int(self.x - 28), int(self.y - 102), 56, 102)
        if self.state == "FLIP":
            return pygame.Rect(int(self.x - 30), int(self.y - 124), 60, 80)
        return pygame.Rect(int(self.x - 26), int(self.y - 172), 52, 172)

    def get_active_hitbox(self) -> pygame.Rect | None:
        if self.state != "ATTACK" or not self.current_move or self.move_has_hit:
            return None
        move = MOVES[self.current_move]
        t = self.state_timer
        if move["startup"] <= t <= (move["startup"] + move["active"]):
            reach = move["reach"]
            box_h = move["box_h"]
            top = int(self.y + move["height_offset"])
            strike_dir = -self.facing if move.get("reverse") else self.facing
            if strike_dir == 1:
                left = int(self.x + 14)
            else:
                left = int(self.x - 14 - reach)
            return pygame.Rect(left, top, reach, box_h)
        return None

    def start_attack(self, move_key: str) -> bool:
        if move_key not in MOVES:
            return False
        if self.state in ("HITSTUN", "KNOCKDOWN", "ATTACK"):
            return False
        self.state = "ATTACK"
        self.current_move = move_key
        self.state_timer = 0.0
        self.move_has_hit = False
        self.jump_buffer_timer = 0.0
        self.flip_angle = 0.0
        if self.on_ground:
            self.vx = (
                self.facing * 64.0
                if move_key in ("PALM", "HIGH_KICK", "DIAG_PUNCH")
                else 0.0
            )
        return True

    def is_blocking_against(self, attacker: "Fighter", move_data: dict) -> bool:
        if self.state in ("ATTACK", "HITSTUN", "KNOCKDOWN", "JUMP", "FLIP"):
            return False
        if (attacker.x > self.x and self.facing != 1) or (
            attacker.x < self.x and self.facing != -1
        ):
            return False
        if move_data["low"]:
            return self.is_crouching
        return self.state in ("IDLE", "BLOCK") or (
            self.state == "WALK" and self.vx * self.facing < 0
        )

    def apply_hit(self, attacker: "Fighter", move_key: str) -> str:
        move = MOVES[move_key]
        if self.is_blocking_against(attacker, move):
            self.state = "BLOCK"
            self.state_timer = 0.16
            self.vx = -self.facing * (move["knockback"] * 0.42)
            return "BLOCKED"

        push_dir = -attacker.facing if move.get("reverse") else attacker.facing
        self.vx = push_dir * move["knockback"]
        self.flip_angle = 0.0
        if move["knockdown"]:
            self.state = "KNOCKDOWN"
            self.state_timer = 0.65
            self.vy = -330.0
        else:
            self.state = "HITSTUN"
            self.state_timer = 0.24
        self.current_move = None
        return "HIT"

    def _launch_jump_or_flip(self, forward: bool, backward: bool) -> str:
        self.jump_buffer_timer = 0.0
        if forward:
            self.vy = FLIP_VELOCITY
            self.vx = self.facing * FLIP_SPEED
            self.state = "FLIP"
            self.flip_dir = 1
            self.flip_angle = 0.0
        elif backward:
            self.vy = FLIP_VELOCITY * 0.96
            self.vx = -self.facing * (FLIP_SPEED * 0.92)
            self.state = "FLIP"
            self.flip_dir = -1
            self.flip_angle = 0.0
        else:
            self.vy = JUMP_VELOCITY
            self.vx = 0.0
            self.state = "JUMP"
        return "whoosh"

    def process_input(
        self, controls: dict[str, bool], opponent: "Fighter", dt: float = 1.0 / 60.0
    ) -> str | None:
        if not self.can_act:
            return None

        left = controls.get("left", False)
        right = controls.get("right", False)
        up = controls.get("up", False)
        down = controls.get("down", False)
        punch = controls.get("punch", False)
        kick = controls.get("kick", False)

        if self.on_ground and self.state == "IDLE" and not (left or right):
            self.facing = 1 if opponent.x >= self.x else -1

        forward = (right and self.facing == 1) or (left and self.facing == -1)
        backward = (left and self.facing == 1) or (right and self.facing == -1)

        if punch:
            if not self.on_ground:
                if self.start_attack("JUMP_KICK"):
                    return "whoosh"
            elif up and forward:
                if self.start_attack("DIAG_PUNCH"):
                    return "kiai"
            elif down:
                if self.start_attack("LOW_PUNCH"):
                    return "whoosh"
            elif backward:
                if self.start_attack("BACK_KICK"):
                    return "kiai"
            elif forward:
                if self.start_attack("PALM"):
                    return "kiai"
            else:
                if self.start_attack("JAB"):
                    return "whoosh"

        if kick:
            if not self.on_ground:
                if self.start_attack("JUMP_KICK"):
                    return "whoosh"
            elif down:
                if self.start_attack("SWEEP"):
                    return "whoosh"
            elif backward:
                if self.start_attack("BACK_KICK"):
                    return "kiai"
            elif forward:
                if self.start_attack("HIGH_KICK"):
                    return "kiai"
            else:
                if self.start_attack("SIDE_KICK"):
                    return "whoosh"

        if self.on_ground:
            if up:
                if forward or backward:
                    return self._launch_jump_or_flip(forward, backward)
                if self.jump_buffer_timer <= 0.0:
                    self.jump_buffer_timer = JUMP_BUFFER_WINDOW
                else:
                    self.jump_buffer_timer -= dt
                    if self.jump_buffer_timer <= 0.0:
                        return self._launch_jump_or_flip(False, False)
                return None
            elif self.jump_buffer_timer > 0.0:
                return self._launch_jump_or_flip(forward, backward)

            if down:
                self.state = "CROUCH"
                self.vx = 0.0
                return None

            speed_mult = min(1.32, 1.0 + 0.05 * max(0, getattr(self, "cycle", 1) - 1)) if self.is_ai else 1.0
            if forward:
                self.state = "WALK"
                self.vx = self.facing * WALK_SPEED * speed_mult
                return None

            if backward:
                self.state = "WALK"
                self.vx = -self.facing * RETREAT_SPEED * speed_mult
                return None

            self.state = "IDLE"
            self.vx = 0.0

        return None

    def think_ai(self, dt: float, opponent: "Fighter") -> dict[str, bool]:
        base_cfg = DIFFICULTY_LEVELS.get(self.difficulty, DIFFICULTY_LEVELS["BROWN BELT"])
        style = self.ai_style or {}
        c_step = max(0, getattr(self, "cycle", 1) - 1)
        react_mult = 0.84 ** c_step
        block_boost = 1.0 + 0.08 * c_step
        aggr_boost = 1.0 + 0.07 * c_step
        cfg = {
            "reaction_time": max(0.065, base_cfg["reaction_time"] * react_mult),
            "block_chance": max(0.05, min(0.94, base_cfg["block_chance"] * style.get("block_mult", 1.0) * block_boost)),
            "aggression": max(0.05, min(0.95, base_cfg["aggression"] * style.get("aggression_mult", 1.0) * aggr_boost)),
            "preferred_range": max(82, base_cfg["preferred_range"] + int(style.get("range_delta", 0)) - c_step * 2),
        }
        self.ai_timer -= dt
        dist = abs(opponent.x - self.x)

        controls = {
            "left": False,
            "right": False,
            "up": False,
            "down": False,
            "punch": False,
            "kick": False,
        }

        behind = (opponent.x > self.x and self.facing == -1) or (
            opponent.x < self.x and self.facing == 1
        )
        if behind and dist < 134 and self.ai_timer <= 0:
            self.ai_timer = cfg["reaction_time"]
            if self.facing == 1:
                controls["left"] = True
            else:
                controls["right"] = True
            controls["punch"] = True
            return controls

        if opponent.state == "ATTACK" and dist < 168 and self.ai_timer <= 0:
            self.ai_timer = cfg["reaction_time"]
            if random.random() < cfg["block_chance"]:
                if opponent.current_move in ("LOW_PUNCH", "SWEEP"):
                    self.ai_intent = "CROUCH_BLOCK"
                else:
                    self.ai_intent = "GUARD"
            else:
                self.ai_intent = "BACKFLIP" if random.random() < 0.35 else "IDLE"

        elif self.ai_timer <= 0:
            self.ai_timer = cfg["reaction_time"] * random.uniform(0.8, 1.3)
            if dist > cfg["preferred_range"] + 30:
                self.ai_intent = "ADVANCE"
            elif dist < 60:
                self.ai_intent = random.choice(["JAB", "FRONT_FLIP", "SWEEP"])
            else:
                if random.random() < cfg["aggression"]:
                    self.ai_intent = random.choice(
                        ["JAB", "PALM", "DIAG_PUNCH", "SIDE_KICK", "HIGH_KICK", "SWEEP"]
                    )
                else:
                    self.ai_intent = random.choice(["GUARD", "RETREAT", "ADVANCE"])

        if self.ai_intent == "ADVANCE":
            if self.facing == 1:
                controls["right"] = True
            else:
                controls["left"] = True
        elif self.ai_intent == "RETREAT":
            if self.facing == 1:
                controls["left"] = True
            else:
                controls["right"] = True
        elif self.ai_intent == "CROUCH_BLOCK":
            controls["down"] = True
        elif self.ai_intent == "FRONT_FLIP":
            controls["up"] = True
            if self.facing == 1:
                controls["right"] = True
            else:
                controls["left"] = True
            self.ai_intent = "IDLE"
        elif self.ai_intent == "BACKFLIP":
            controls["up"] = True
            if self.facing == 1:
                controls["left"] = True
            else:
                controls["right"] = True
            self.ai_intent = "IDLE"
        elif self.ai_intent == "JAB":
            controls["punch"] = True
            self.ai_intent = "IDLE"
        elif self.ai_intent == "PALM":
            if self.facing == 1:
                controls["right"] = True
            else:
                controls["left"] = True
            controls["punch"] = True
            self.ai_intent = "IDLE"
        elif self.ai_intent == "DIAG_PUNCH":
            controls["up"] = True
            if self.facing == 1:
                controls["right"] = True
            else:
                controls["left"] = True
            controls["punch"] = True
            self.ai_intent = "IDLE"
        elif self.ai_intent == "SIDE_KICK":
            controls["kick"] = True
            self.ai_intent = "IDLE"
        elif self.ai_intent == "HIGH_KICK":
            if self.facing == 1:
                controls["right"] = True
            else:
                controls["left"] = True
            controls["kick"] = True
            self.ai_intent = "IDLE"
        elif self.ai_intent == "SWEEP":
            controls["down"] = True
            controls["kick"] = True
            self.ai_intent = "IDLE"

        return controls

    def update(self, dt: float, opponent: "Fighter") -> None:
        self.anim_time += dt

        if self.state == "ATTACK" and self.current_move:
            move = MOVES[self.current_move]
            total = move["startup"] + move["active"] + move["recovery"]
            self.state_timer += dt
            if self.state_timer >= total:
                self.current_move = None
                self.move_has_hit = False
                self.state = "IDLE" if self.on_ground else "JUMP"

        elif self.state in ("HITSTUN", "BLOCK", "KNOCKDOWN"):
            self.state_timer -= dt
            if self.state_timer <= 0:
                self.state = "IDLE" if self.on_ground else "JUMP"

        if self.state == "FLIP":
            spin_speed = 540.0
            self.flip_angle -= self.facing * self.flip_dir * spin_speed * dt

        if not self.on_ground or self.vy < 0:
            self.vy += GRAVITY * dt
            self.y += self.vy * dt
            if self.y >= FLOOR_Y:
                self.y = float(FLOOR_Y)
                self.vy = 0.0
                self.flip_angle = 0.0
                if self.state in ("JUMP", "FLIP"):
                    self.state = "IDLE"
                    self.facing = 1 if opponent.x >= self.x else -1

        self.x += self.vx * dt
        if self.on_ground and self.state in ("IDLE", "CROUCH", "HITSTUN", "BLOCK", "KNOCKDOWN"):
            self.vx *= max(0.0, 1.0 - 14.0 * dt)

        self.x = max(ARENA_LEFT, min(ARENA_RIGHT, self.x))
