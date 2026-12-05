"""
16-bit arcade pixel-art renderer for KungFu Montenegro.
Combines crisp 2x pixel-art martial artist sprites with four authentic
Montenegrin stages, floor reflections, spark particles, and retro HUD.
"""

from __future__ import annotations

import math
import random
import pygame

from config import (
    BASE_HEIGHT,
    BASE_WIDTH,
    FLOOR_Y,
    GAME_SUBTITLE,
    GAME_TITLE,
    PALETTE,
    POINTS_TO_WIN,
    STAGES,
    VERSION,
)
from fighter import Fighter
from sprites import SpriteSheetBank


class Particle:
    def __init__(
        self,
        x: float,
        y: float,
        vx: float,
        vy: float,
        color: tuple[int, int, int],
        life: float,
        size: int = 3,
    ) -> None:
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.color = color
        self.life = life
        self.max_life = life
        self.size = size

    def update(self, dt: float) -> bool:
        self.life -= dt
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.vy += 260.0 * dt
        return self.life > 0


class ArcadeRenderer:
    """Renders onto a 640x360 canvas and scales cleanly to target display."""

    def __init__(self) -> None:
        self.canvas = pygame.Surface((BASE_WIDTH, BASE_HEIGHT))
        self.stage_index = 0
        self.stage_backdrops: list[pygame.Surface] = [
            self._build_stage_backdrop(i) for i in range(len(STAGES))
        ]
        self.sprite_banks: dict[str, SpriteSheetBank] = {}
        self.particles: list[Particle] = []
        self.shake_timer: float = 0.0
        self.shake_intensity: float = 0.0
        self.banner_text: str = ""
        self.banner_subtext: str = ""
        self.banner_timer: float = 0.0

        self.font_title = pygame.font.SysFont("monospace", 30, bold=True)
        self.font_large = pygame.font.SysFont("monospace", 22, bold=True)
        self.font_med = pygame.font.SysFont("monospace", 14, bold=True)
        self.font_small = pygame.font.SysFont("monospace", 11, bold=True)

    def _get_sprite_bank(self, f: Fighter) -> SpriteSheetBank:
        key = f"{f.suit_color}_{f.belt_color}"
        if key not in self.sprite_banks:
            self.sprite_banks[key] = SpriteSheetBank(
                suit_color=f.suit_color,
                shade_color=f.shade_color,
                stripe_color=f.stripe_color,
                belt_color=f.belt_color,
            )
        return self.sprite_banks[key]

    @property
    def current_stage(self) -> dict:
        return STAGES[self.stage_index]

    def set_stage(self, idx: int) -> None:
        self.stage_index = idx % len(STAGES)

    def cycle_stage(self) -> dict:
        self.stage_index = (self.stage_index + 1) % len(STAGES)
        return self.current_stage

    def trigger_shake(self, duration: float = 0.14, intensity: float = 4.0) -> None:
        self.shake_timer = duration
        self.shake_intensity = intensity

    def show_banner(self, text: str, subtext: str = "", duration: float = 1.4) -> None:
        self.banner_text = text
        self.banner_subtext = subtext
        self.banner_timer = duration

    def spawn_hit_sparks(
        self, x: float, y: float, direction: int, blocked: bool = False
    ) -> None:
        count = 10 if blocked else 18
        colors = (
            [(140, 210, 255), (235, 248, 255)]
            if blocked
            else [(255, 235, 95), (255, 145, 45), (255, 255, 255)]
        )
        for _ in range(count):
            speed = random.uniform(60, 220)
            angle = random.uniform(-0.9, 0.9)
            vx = direction * math.cos(angle) * speed
            vy = math.sin(angle) * speed - random.uniform(20, 90)
            self.particles.append(
                Particle(
                    x=x,
                    y=y,
                    vx=vx,
                    vy=vy,
                    color=random.choice(colors),
                    life=random.uniform(0.18, 0.36),
                    size=random.choice([2, 3]),
                )
            )

    def spawn_dust(self, x: float, y: float) -> None:
        for _ in range(6):
            self.particles.append(
                Particle(
                    x=x + random.uniform(-8, 8),
                    y=y - 2,
                    vx=random.uniform(-45, 45),
                    vy=random.uniform(-45, -10),
                    color=(190, 175, 155),
                    life=random.uniform(0.2, 0.35),
                    size=2,
                )
            )

    def update_effects(self, dt: float) -> None:
        if self.shake_timer > 0:
            self.shake_timer = max(0.0, self.shake_timer - dt)
        if self.banner_timer > 0:
            self.banner_timer = max(0.0, self.banner_timer - dt)
        self.particles = [p for p in self.particles if p.update(dt)]

    @staticmethod
    def _lerp_color(
        c1: tuple[int, int, int], c2: tuple[int, int, int], t: float
    ) -> tuple[int, int, int]:
        return (
            int(c1[0] + (c2[0] - c1[0]) * t),
            int(c1[1] + (c2[1] - c1[1]) * t),
            int(c1[2] + (c2[2] - c1[2]) * t),
        )

    def _build_stage_backdrop(self, idx: int) -> pygame.Surface:
        st = STAGES[idx]
        surf = pygame.Surface((BASE_WIDTH, BASE_HEIGHT))

        for y in range(236):
            ratio = y / 236.0
            if ratio < 0.55:
                c = self._lerp_color(st["sky_top"], st["sky_mid"], ratio / 0.55)
            else:
                c = self._lerp_color(st["sky_mid"], st["sky_low"], (ratio - 0.55) / 0.45)
            pygame.draw.line(surf, c, (0, y), (BASE_WIDTH, y))

        sid = st["id"]
        if sid == "JADRAN":
            pygame.draw.circle(surf, (255, 150, 72), (320, 165), 46)
            pygame.draw.circle(surf, (255, 232, 145), (320, 165), 34)
            for sy in range(168, 200, 5):
                pygame.draw.line(surf, st["sky_low"], (270, sy), (370, sy), 2)
            ridge = [
                (0, 230), (0, 180), (95, 146), (190, 188),
                (290, 162), (410, 195), (520, 152), (640, 176), (640, 230),
            ]
            pygame.draw.polygon(surf, (36, 24, 54), ridge)
            pygame.draw.rect(surf, (24, 42, 78), (0, 230, BASE_WIDTH, 62))

        elif sid == "SKADAR":
            pygame.draw.circle(surf, (252, 244, 210), (475, 118), 26)
            prokletije = [
                (0, 224), (60, 172), (130, 190), (210, 155),
                (300, 184), (390, 148), (490, 180), (580, 158), (640, 182), (640, 224),
            ]
            pygame.draw.polygon(surf, (78, 118, 132), prokletije)
            pygame.draw.polygon(surf, (34, 74, 62), [(130, 228), (195, 166), (265, 228)])
            pygame.draw.polygon(surf, (42, 86, 68), [(355, 228), (425, 158), (505, 228)])
            pygame.draw.rect(surf, (28, 86, 92), (0, 228, BASE_WIDTH, 64))

        elif sid == "DURMITOR":
            pygame.draw.circle(surf, (236, 242, 255), (150, 96), 20)
            peaks = [
                (0, 228), (45, 150), (110, 178), (185, 108),
                (245, 162), (325, 92), (395, 158), (470, 114),
                (555, 168), (640, 134), (640, 228),
            ]
            pygame.draw.polygon(surf, (48, 62, 88), peaks)
            pygame.draw.polygon(surf, (226, 236, 248), [(185, 108), (166, 132), (188, 128), (204, 135)])
            pygame.draw.polygon(surf, (226, 236, 248), [(325, 92), (302, 124), (326, 118), (348, 126)])
            pygame.draw.polygon(surf, (226, 236, 248), [(470, 114), (452, 138), (472, 134), (490, 140)])
            pygame.draw.rect(surf, (18, 48, 62), (0, 228, BASE_WIDTH, 64))

        elif sid == "CITY_KVART":
            rng = random.Random(1972)
            for _ in range(38):
                sx = rng.randint(10, BASE_WIDTH - 10)
                sy = rng.randint(42, 145)
                surf.set_at((sx, sy), (210, 220, 245))

            buildings = [
                (18, 124, 92, 168, (22, 26, 44)),
                (122, 104, 108, 188, (28, 32, 54)),
                (248, 132, 96, 160, (20, 24, 42)),
                (362, 98, 116, 194, (26, 30, 52)),
                (494, 118, 128, 174, (22, 26, 46)),
            ]
            for bx, by, bw, bh, bcol in buildings:
                pygame.draw.rect(surf, bcol, (bx, by, bw, bh))
                pygame.draw.rect(surf, (46, 54, 84), (bx, by, bw, bh), 1)
                for wy in range(by + 12, FLOOR_Y - 18, 16):
                    for wx in range(bx + 10, bx + bw - 14, 18):
                        lit = rng.random() < 0.45
                        wcol = (255, 214, 110) if lit else (16, 18, 32)
                        pygame.draw.rect(surf, wcol, (wx, wy, 9, 8))

        return surf

    def _draw_arena(self, p1: Fighter, p2: Fighter, elapsed: float) -> None:
        st = self.current_stage
        self.canvas.blit(self.stage_backdrops[self.stage_index], (0, 0))

        mid_x = (p1.x + p2.x) * 0.5
        parallax = (mid_x - BASE_WIDTH * 0.5) * -0.06
        sid = st["id"]

        if sid == "JADRAN":
            isle_x = int(148 + parallax)
            pygame.draw.ellipse(self.canvas, (30, 22, 42), (isle_x, 196, 68, 36))
            pygame.draw.line(self.canvas, (30, 22, 42), (isle_x - 24, 226), (isle_x + 12, 222), 4)
            lh_x = int(508 + parallax)
            pygame.draw.rect(self.canvas, (30, 22, 42), (lh_x, 172, 10, 58))
            pygame.draw.circle(self.canvas, (255, 232, 130), (lh_x + 5, 170), 4)
            for row in range(6):
                wy = 236 + row * 9
                w = 56 - row * 6 + int(math.sin(elapsed * 3.0 + row) * 6)
                wx = int(BASE_WIDTH // 2 - w // 2 + math.sin(elapsed * 2.0 + row) * 4)
                pygame.draw.line(self.canvas, (238, 134, 74), (wx, wy), (wx + w, wy), 2)

        elif sid == "SKADAR":
            bridge_x = int(75 + parallax)
            pygame.draw.rect(self.canvas, (62, 68, 74), (bridge_x, 214, 150, 14))
            for arch in range(3):
                pygame.draw.circle(
                    self.canvas, (28, 86, 92), (bridge_x + 28 + arch * 46, 228), 14
                )
            boat_x = int(340 + math.sin(elapsed * 0.45) * 35 + parallax)
            pygame.draw.polygon(
                self.canvas,
                (52, 34, 24),
                [(boat_x - 24, 246), (boat_x + 24, 246), (boat_x + 16, 253), (boat_x - 16, 253)],
            )
            for lx in (110, 145, 480, 520, 545):
                pygame.draw.ellipse(self.canvas, (44, 128, 72), (lx, 266, 16, 6))

        elif sid == "DURMITOR":
            for tx in range(-10, BASE_WIDTH + 20, 26):
                px = int(tx + parallax * 1.2)
                h = 34 + (tx % 17)
                pygame.draw.polygon(
                    self.canvas,
                    (18, 44, 34),
                    [(px, 228), (px + 11, 228 - h), (px + 22, 228)],
                )
            for row in range(5):
                wy = 238 + row * 10
                wx = int(180 + math.sin(elapsed * 1.8 + row) * 14)
                pygame.draw.line(self.canvas, (56, 112, 134), (wx, wy), (wx + 90, wy), 2)

        elif sid == "CITY_KVART":
            neon1_x = int(146 + parallax)
            pygame.draw.rect(self.canvas, (220, 48, 92), (neon1_x, 218, 56, 14), 2)
            lbl1 = self.font_small.render("CAFE", True, (255, 110, 150))
            self.canvas.blit(lbl1, (neon1_x + 12, 220))

            neon2_x = int(392 + parallax)
            pygame.draw.rect(self.canvas, (48, 210, 235), (neon2_x, 214, 68, 14), 2)
            lbl2 = self.font_small.render("DOJO PG", True, (120, 238, 255))
            self.canvas.blit(lbl2, (neon2_x + 10, 216))

            for lx in (95, 320, 545):
                lamp_x = int(lx + parallax * 1.1)
                pygame.draw.rect(self.canvas, (55, 62, 82), (lamp_x - 2, 198, 4, 94))
                pygame.draw.circle(self.canvas, (255, 226, 140), (lamp_x, 196), 5)

        pygame.draw.rect(
            self.canvas, st["floor_base"], (0, FLOOR_Y, BASE_WIDTH, BASE_HEIGHT - FLOOR_Y)
        )
        pygame.draw.line(
            self.canvas, st["floor_trim"], (0, FLOOR_Y), (BASE_WIDTH, FLOOR_Y), 3
        )
        for px in range(20, BASE_WIDTH, 48):
            pygame.draw.line(
                self.canvas, st["floor_trim"], (px, FLOOR_Y + 3), (px - 10, BASE_HEIGHT), 1
            )

    def _resolve_pose_name(self, f: Fighter) -> str:
        if f.state == "KNOCKDOWN":
            return "KNOCKDOWN"
        if f.state == "HITSTUN":
            return "HITSTUN"
        if f.state == "BLOCK":
            return "BLOCK"
        if f.state == "ATTACK" and f.current_move:
            if f.current_move == "LOW_PUNCH":
                return "JAB"
            return f.current_move
        if f.state == "FLIP":
            return "JUMP"
        if not f.on_ground:
            return "JUMP"
        if f.state == "CROUCH":
            return "CROUCH"
        if f.state == "WALK":
            frame = int(f.anim_time * 10.0) % 2
            return "WALK_1" if frame == 0 else "WALK_2"
        return "IDLE"

    def _draw_fighter(self, f: Fighter, is_reflection: bool = False) -> None:
        bank = self._get_sprite_bank(f)
        pose = self._resolve_pose_name(f)
        angle = f.flip_angle if f.state == "FLIP" else 0.0
        sprite = bank.get_sprite(pose, f.facing, angle=angle)

        x = int(f.x)
        y = int(f.y)

        if is_reflection:
            alpha = self.current_stage["reflection_alpha"]
            flipped = pygame.transform.flip(sprite, False, True)
            flipped.set_alpha(alpha)
            rect = flipped.get_rect(midtop=(x, FLOOR_Y + 2))
            self.canvas.blit(flipped, rect.topleft)
            return

        shadow_w = 34 if f.on_ground else max(14, int(34 - (FLOOR_Y - f.y) * 0.14))
        pygame.draw.ellipse(
            self.canvas, (18, 16, 20), (x - shadow_w // 2, FLOOR_Y - 3, shadow_w, 7)
        )

        bob = int(math.sin(f.anim_time * 7.0) * 1.5) if f.state == "IDLE" else 0
        if abs(angle) > 1.0:
            rect = sprite.get_rect(center=(x, y - 34))
        else:
            rect = sprite.get_rect(midbottom=(x, y + bob))
        self.canvas.blit(sprite, rect.topleft)

    def _draw_hud(
        self,
        p1: Fighter,
        p2: Fighter,
        round_timer: float,
        mode_text: str,
        audio_label: str,
    ) -> None:
        pygame.draw.rect(self.canvas, PALETTE["hud_bg"], (0, 0, BASE_WIDTH, 38))
        pygame.draw.line(self.canvas, PALETTE["hud_border"], (0, 38), (BASE_WIDTH, 38), 2)

        p1_lbl = self.font_med.render(p1.name, True, PALETTE["text_gold"])
        self.canvas.blit(p1_lbl, (16, 6))
        self._draw_point_orbs(16, 23, p1.score, PALETTE["p1_suit"])

        p2_lbl = self.font_med.render(p2.name, True, PALETTE["text_light"])
        self.canvas.blit(p2_lbl, (BASE_WIDTH - 16 - p2_lbl.get_width(), 6))
        self._draw_point_orbs(
            BASE_WIDTH - 16 - int(POINTS_TO_WIN) * 18, 23, p2.score, PALETTE["p2_belt"]
        )

        sec = max(0, int(math.ceil(round_timer)))
        timer_surf = self.font_large.render(f"{sec:02d}", True, PALETTE["text_gold"])
        self.canvas.blit(timer_surf, (BASE_WIDTH // 2 - timer_surf.get_width() // 2, 7))

        stage_short = self.current_stage["short_name"]
        status = (
            f"{mode_text} | {stage_short} | [B] STAGE | [M] {audio_label} | [F1] CONTROLS"
        )
        st_surf = self.font_small.render(status, True, PALETTE["text_dim"])
        self.canvas.blit(
            st_surf, (BASE_WIDTH // 2 - st_surf.get_width() // 2, BASE_HEIGHT - 16)
        )

    def _draw_point_orbs(
        self, x: int, y: int, score: float, fill_color: tuple[int, int, int]
    ) -> None:
        total = int(POINTS_TO_WIN)
        for i in range(total):
            cx = x + i * 18 + 6
            pygame.draw.circle(self.canvas, (55, 58, 74), (cx, y + 5), 6)
            if score >= i + 1.0:
                pygame.draw.circle(self.canvas, fill_color, (cx, y + 5), 5)
            elif score >= i + 0.5:
                pygame.draw.rect(self.canvas, fill_color, (cx - 5, y, 5, 10))
            pygame.draw.circle(self.canvas, PALETTE["hud_border"], (cx, y + 5), 6, 1)

    def render_fight(
        self,
        target: pygame.Surface,
        p1: Fighter,
        p2: Fighter,
        round_timer: float,
        elapsed: float,
        mode_text: str,
        audio_label: str,
        show_help: bool = False,
    ) -> None:
        self._draw_arena(p1, p2, elapsed)

        self._draw_fighter(p1, is_reflection=True)
        self._draw_fighter(p2, is_reflection=True)
        self._draw_fighter(p1)
        self._draw_fighter(p2)

        for p in self.particles:
            pygame.draw.rect(
                self.canvas, p.color, (int(p.x), int(p.y), p.size, p.size)
            )

        self._draw_hud(p1, p2, round_timer, mode_text, audio_label)

        if self.banner_timer > 0 and self.banner_text:
            box = pygame.Surface((400, 56), pygame.SRCALPHA)
            box.fill((12, 12, 24, 215))
            pygame.draw.rect(box, PALETTE["hud_border"], (0, 0, 400, 56), 2)
            t1 = self.font_large.render(self.banner_text, True, PALETTE["text_gold"])
            box.blit(t1, (200 - t1.get_width() // 2, 8))
            if self.banner_subtext:
                t2 = self.font_small.render(
                    self.banner_subtext, True, PALETTE["text_light"]
                )
                box.blit(t2, (200 - t2.get_width() // 2, 35))
            self.canvas.blit(box, (BASE_WIDTH // 2 - 200, 92))

        if show_help:
            self._draw_help_overlay()

        self._blit_scaled(target)

    def _draw_help_overlay(self) -> None:
        overlay = pygame.Surface((564, 244), pygame.SRCALPHA)
        overlay.fill((10, 12, 24, 238))
        pygame.draw.rect(overlay, PALETTE["hud_border"], (0, 0, 564, 244), 2)

        lines = [
            "KUNGFU MONTENEGRO - CONTROLS & IK MOVES (PAUSED)",
            "----------------------------------------------------------------",
            "PLAYER 1 (Arrows):  Arrows Move/Jump | SPACE or Z = Fire | X = Kick",
            "PLAYER 2 (WASD):    W/A/S/D Move     | F = Fire          | G = Kick",
            "ACROBATICS:         Up+Fwd = Front Flip (Switch Sides) | Up+Back = Backflip",
            "IK 8-WAY FIRE:      Fire = Jab | Fwd+Fire = Palm | Back+Fire = Back Kick",
            "                    Down+Fire = Low Punch | Fwd+Kick = Head Kick | Dn+Kick = Sweep",
            "GUARD & SYSTEM:     Neutral/Back = High Guard | Down = Low Guard | [B] Arena",
        ]
        for idx, line in enumerate(lines):
            color = PALETTE["text_gold"] if idx == 0 else PALETTE["text_light"]
            surf = self.font_small.render(line, True, color)
            overlay.blit(surf, (14, 16 + idx * 26))

        self.canvas.blit(overlay, (BASE_WIDTH // 2 - 282, 58))

    def render_menu(
        self,
        target: pygame.Surface,
        p1: Fighter,
        p2: Fighter,
        elapsed: float,
        menu_items: list[str],
        selected_idx: int,
        res_label: str,
        audio_label: str,
    ) -> None:
        self._draw_arena(p1, p2, elapsed)
        self._draw_fighter(p1)
        self._draw_fighter(p2)

        panel = pygame.Surface((496, 254), pygame.SRCALPHA)
        panel.fill((10, 12, 24, 224))
        pygame.draw.rect(panel, PALETTE["hud_border"], (0, 0, 496, 254), 2)

        title = self.font_title.render(GAME_TITLE, True, PALETTE["text_gold"])
        sub = self.font_small.render(
            f"{GAME_SUBTITLE}  v{VERSION}", True, PALETTE["text_light"]
        )
        panel.blit(title, (248 - title.get_width() // 2, 10))
        panel.blit(sub, (248 - sub.get_width() // 2, 44))

        for idx, item in enumerate(menu_items):
            is_sel = idx == selected_idx
            prefix = "> " if is_sel else "  "
            color = PALETTE["text_gold"] if is_sel else PALETTE["text_light"]
            lbl = self.font_med.render(prefix + item, True, color)
            panel.blit(lbl, (64, 68 + idx * 21))

        stage_line = f"< ARENA: {self.current_stage['name']} >"
        st_lbl = self.font_small.render(stage_line, True, (125, 225, 255))
        panel.blit(st_lbl, (248 - st_lbl.get_width() // 2, 182))

        ctrl_hint = "P1: ARROWS + SPACE/Z/X   |   P2: WASD + F/G   |   [F1] MOVE LIST"
        ch_lbl = self.font_small.render(ctrl_hint, True, PALETTE["text_gold"])
        panel.blit(ch_lbl, (248 - ch_lbl.get_width() // 2, 204))

        foot = self.font_small.render(
            f"[UP/DN] Mode  [LT/RT] Arena  [ENTER] Fight  [R] {res_label}  [M] {audio_label}",
            True,
            PALETTE["text_dim"],
        )
        panel.blit(foot, (248 - foot.get_width() // 2, 226))

        self.canvas.blit(panel, (BASE_WIDTH // 2 - 248, 40))
        self._blit_scaled(target)

    def _blit_scaled(self, target: pygame.Surface) -> None:
        scaled = pygame.transform.scale(self.canvas, target.get_size())
        ox, oy = 0, 0
        if self.shake_timer > 0:
            mag = int(self.shake_intensity)
            ox = random.randint(-mag, mag)
            oy = random.randint(-mag, mag)
        target.blit(scaled, (ox, oy))
