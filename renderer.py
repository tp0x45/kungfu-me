"""
Native 1280x720 HD 16-bit arcade renderer for KungFu Montenegro v0.7.0.
Includes enriched Montenegrin scenery with mountain water reflections,
animated Montenegrin Referee, belt rank & outfit display, gamepad status,
IK+ Ball Deflection bonus round rendering, and [F1]/[F2] overlays.
"""

from __future__ import annotations

import math
import random
import pygame

from bonus import BonusBallChallenge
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
from sprites import render_fighter_hd, render_referee_hd


class Particle:
    def __init__(
        self,
        x: float,
        y: float,
        vx: float,
        vy: float,
        color: tuple[int, int, int],
        life: float,
        size: int = 5,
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
        self.vy += 480.0 * dt
        return self.life > 0


class ArcadeRenderer:
    """Renders natively at 1280x720 HD and scales cleanly to target display."""

    def __init__(self) -> None:
        self.canvas = pygame.Surface((BASE_WIDTH, BASE_HEIGHT))
        self.stage_index = 0
        self.stage_backdrops: list[pygame.Surface] = [
            self._build_stage_backdrop(i) for i in range(len(STAGES))
        ]
        self.particles: list[Particle] = []
        self.shake_timer: float = 0.0
        self.shake_intensity: float = 0.0
        self.banner_text: str = ""
        self.banner_subtext: str = ""
        self.banner_timer: float = 0.0

        self.ref_state: str = "IDLE"
        self.ref_callout: str = ""
        self.ref_timer: float = 0.0

        self.font_title = pygame.font.SysFont("monospace", 54, bold=True)
        self.font_large = pygame.font.SysFont("monospace", 38, bold=True)
        self.font_med = pygame.font.SysFont("monospace", 24, bold=True)
        self.font_small = pygame.font.SysFont("monospace", 18, bold=True)

    @property
    def current_stage(self) -> dict:
        return STAGES[self.stage_index]

    def set_stage(self, idx: int) -> None:
        self.stage_index = idx % len(STAGES)

    def cycle_stage(self) -> dict:
        self.stage_index = (self.stage_index + 1) % len(STAGES)
        return self.current_stage

    def set_referee_call(self, state: str, callout: str = "", duration: float = 1.4) -> None:
        self.ref_state = state
        self.ref_callout = callout
        self.ref_timer = duration

    def trigger_shake(self, duration: float = 0.14, intensity: float = 7.0) -> None:
        self.shake_timer = duration
        self.shake_intensity = intensity

    def show_banner(self, text: str, subtext: str = "", duration: float = 1.4) -> None:
        self.banner_text = text
        self.banner_subtext = subtext
        self.banner_timer = duration

    def spawn_hit_sparks(
        self, x: float, y: float, direction: int, blocked: bool = False
    ) -> None:
        count = 14 if blocked else 24
        colors = (
            [(140, 210, 255), (235, 248, 255)]
            if blocked
            else [(255, 235, 95), (255, 145, 45), (255, 255, 255)]
        )
        for _ in range(count):
            speed = random.uniform(120, 420)
            angle = random.uniform(-0.9, 0.9)
            vx = direction * math.cos(angle) * speed
            vy = math.sin(angle) * speed - random.uniform(40, 170)
            self.particles.append(
                Particle(
                    x=x,
                    y=y,
                    vx=vx,
                    vy=vy,
                    color=random.choice(colors),
                    life=random.uniform(0.20, 0.40),
                    size=random.choice([4, 6]),
                )
            )

    def spawn_dust(self, x: float, y: float) -> None:
        for _ in range(10):
            self.particles.append(
                Particle(
                    x=x + random.uniform(-18, 18),
                    y=y - 4,
                    vx=random.uniform(-90, 90),
                    vy=random.uniform(-90, -20),
                    color=(190, 175, 155),
                    life=random.uniform(0.22, 0.38),
                    size=4,
                )
            )

    def update_effects(self, dt: float) -> None:
        if self.shake_timer > 0:
            self.shake_timer = max(0.0, self.shake_timer - dt)
        if self.banner_timer > 0:
            self.banner_timer = max(0.0, self.banner_timer - dt)
        if self.ref_timer > 0:
            self.ref_timer = max(0.0, self.ref_timer - dt)
            if self.ref_timer <= 0:
                self.ref_state = "IDLE"
                self.ref_callout = ""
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
        horizon_y = 468

        for y in range(horizon_y):
            ratio = y / float(horizon_y)
            if ratio < 0.55:
                c = self._lerp_color(st["sky_top"], st["sky_mid"], ratio / 0.55)
            else:
                c = self._lerp_color(st["sky_mid"], st["sky_low"], (ratio - 0.55) / 0.45)
            pygame.draw.line(surf, c, (0, y), (BASE_WIDTH, y))

        sid = st["id"]
        if sid == "JADRAN":
            for cx, cy, cw, ch in ((210, 145, 190, 28), (940, 130, 230, 32), (480, 195, 150, 22)):
                pygame.draw.ellipse(surf, (132, 48, 82), (cx, cy, cw, ch))
                pygame.draw.ellipse(surf, (244, 136, 72), (cx + 12, cy + ch // 2, cw - 24, ch // 2))

            pygame.draw.circle(surf, (255, 140, 68), (640, 330), 108)
            pygame.draw.circle(surf, (255, 198, 106), (640, 330), 86)
            pygame.draw.circle(surf, (255, 242, 170), (640, 330), 66)
            for sy in range(334, 408, 9):
                pygame.draw.line(surf, st["sky_low"], (525, sy), (755, sy), 3)

            far_ridge = [
                (0, 462), (0, 368), (160, 312), (340, 376),
                (520, 326), (760, 388), (980, 304), (1160, 356),
                (1280, 332), (1280, 462),
            ]
            pygame.draw.polygon(surf, (44, 28, 66), far_ridge)
            near_ridge = [
                (0, 462), (0, 398), (220, 354), (440, 412),
                (680, 384), (910, 342), (1120, 394), (1280, 372), (1280, 462),
            ]
            pygame.draw.polygon(surf, (30, 20, 48), near_ridge)

            for wy in range(462, FLOOR_Y):
                t = (wy - 462) / float(FLOOR_Y - 462)
                sc = self._lerp_color((32, 54, 96), (18, 32, 64), t)
                pygame.draw.line(surf, sc, (0, wy), (BASE_WIDTH, wy))
            refl_poly = [(0, 462), (220, 520), (440, 486), (680, 512), (910, 536), (1280, 462)]
            refl_surf = pygame.Surface((BASE_WIDTH, 130), pygame.SRCALPHA)
            pygame.draw.polygon(
                refl_surf, (22, 18, 44, 85), [(x, y - 462) for x, y in refl_poly]
            )
            surf.blit(refl_surf, (0, 462))

        elif sid == "SKADAR":
            for cx, cy, cw, ch in ((180, 128, 210, 30), (620, 152, 180, 24)):
                pygame.draw.ellipse(surf, (218, 234, 232), (cx, cy, cw, ch))

            pygame.draw.circle(surf, (252, 244, 210), (960, 224), 48)
            prokletije = [
                (0, 456), (110, 344), (240, 382), (410, 306),
                (590, 368), (780, 294), (980, 360), (1150, 316),
                (1280, 358), (1280, 456),
            ]
            pygame.draw.polygon(surf, (82, 124, 138), prokletije)
            pygame.draw.polygon(surf, (34, 76, 64), [(240, 458), (380, 326), (530, 458)])
            pygame.draw.polygon(surf, (46, 94, 74), [(380, 326), (440, 458), (530, 458)])
            pygame.draw.polygon(surf, (38, 84, 66), [(710, 458), (855, 312), (1010, 458)])
            pygame.draw.polygon(surf, (52, 102, 78), [(855, 312), (925, 458), (1010, 458)])
            pygame.draw.rect(surf, (218, 214, 198), (848, 298, 14, 14))

            for wy in range(458, FLOOR_Y):
                t = (wy - 458) / float(FLOOR_Y - 458)
                lc = self._lerp_color((36, 98, 102), (22, 66, 74), t)
                pygame.draw.line(surf, lc, (0, wy), (BASE_WIDTH, wy))
            refl = pygame.Surface((BASE_WIDTH, 132), pygame.SRCALPHA)
            pygame.draw.polygon(refl, (24, 58, 52, 95), [(240, 0), (380, 96), (530, 0)])
            pygame.draw.polygon(refl, (24, 58, 52, 95), [(710, 0), (855, 104), (1010, 0)])
            surf.blit(refl, (0, 458))

        elif sid == "DURMITOR":
            pygame.draw.circle(surf, (238, 244, 255), (290, 184), 38)
            peaks = [
                (0, 458), (90, 298), (210, 356), (365, 206),
                (490, 318), (650, 174), (790, 312), (945, 222),
                (1110, 334), (1280, 266), (1280, 458),
            ]
            pygame.draw.polygon(surf, (48, 64, 92), peaks)
            snow_caps = [
                [(365, 206), (326, 258), (368, 248), (404, 262)],
                [(650, 174), (602, 242), (652, 230), (698, 246)],
                [(945, 222), (906, 272), (948, 264), (986, 276)],
            ]
            for cap in snow_caps:
                pygame.draw.polygon(surf, (230, 240, 252), cap)

            for wy in range(458, FLOOR_Y):
                t = (wy - 458) / float(FLOOR_Y - 458)
                wc = self._lerp_color((20, 56, 72), (12, 36, 48), t)
                pygame.draw.line(surf, wc, (0, wy), (BASE_WIDTH, wy))
            refl = pygame.Surface((BASE_WIDTH, 132), pygame.SRCALPHA)
            pygame.draw.polygon(refl, (16, 36, 54, 95), [(210, 0), (365, 112), (490, 0)])
            pygame.draw.polygon(refl, (16, 36, 54, 95), [(490, 0), (650, 122), (790, 0)])
            surf.blit(refl, (0, 458))

        elif sid == "CITY_KVART":
            rng = random.Random(1972)
            for _ in range(85):
                sx = rng.randint(16, BASE_WIDTH - 16)
                sy = rng.randint(84, 290)
                r = rng.choice([1, 2])
                pygame.draw.circle(surf, (215, 225, 248), (sx, sy), r)

            pygame.draw.circle(surf, (246, 242, 214), (1080, 134), 24)
            pygame.draw.circle(surf, st["sky_top"], (1090, 128), 22)

            buildings = [
                (26, 248, 188, 342, (22, 26, 44)),
                (236, 198, 220, 392, (28, 32, 54)),
                (484, 260, 198, 330, (20, 24, 42)),
                (712, 188, 238, 402, (26, 30, 52)),
                (976, 228, 274, 362, (22, 26, 46)),
            ]
            for bx, by, bw, bh, bcol in buildings:
                pygame.draw.rect(surf, bcol, (bx, by, bw, bh))
                pygame.draw.rect(surf, (52, 60, 94), (bx, by, bw, bh), 2)
                pygame.draw.rect(surf, (38, 44, 72), (bx + 24, by - 14, bw - 48, 14))
                pygame.draw.rect(surf, (34, 46, 74), (bx + 12, FLOOR_Y - 36, bw - 24, 32))
                for wy in range(by + 22, FLOOR_Y - 48, 30):
                    for wx in range(bx + 18, bx + bw - 26, 34):
                        lit = rng.random() < 0.48
                        wcol = (255, 216, 118) if lit else (16, 18, 32)
                        pygame.draw.rect(surf, wcol, (wx, wy, 18, 15))
                        if lit:
                            pygame.draw.rect(surf, (255, 244, 196), (wx + 2, wy + 2, 6, 5))

        return surf

    def _draw_arena(self, p1: Fighter, p2: Fighter, elapsed: float) -> None:
        st = self.current_stage
        self.canvas.blit(self.stage_backdrops[self.stage_index], (0, 0))

        mid_x = (p1.x + p2.x) * 0.5
        parallax = (mid_x - BASE_WIDTH * 0.5) * -0.06
        sid = st["id"]

        if sid == "JADRAN":
            isle_x = int(285 + parallax)
            pygame.draw.ellipse(self.canvas, (34, 24, 46), (isle_x, 394, 146, 72))
            for rx in range(isle_x + 22, isle_x + 118, 18):
                pygame.draw.rect(self.canvas, (148, 62, 48), (rx, 412, 12, 8))
            pygame.draw.line(self.canvas, (38, 28, 52), (isle_x - 52, 456), (isle_x + 24, 448), 7)

            sail_x = int((860 - elapsed * 14) % BASE_WIDTH)
            pygame.draw.polygon(
                self.canvas, (238, 224, 206), [(sail_x, 452), (sail_x + 16, 452), (sail_x + 2, 422)]
            )

            lh_x = int(1015 + parallax)
            pygame.draw.rect(self.canvas, (32, 24, 44), (lh_x, 344, 18, 118))
            pygame.draw.circle(self.canvas, (255, 236, 140), (lh_x + 9, 340), 8)

            for g in range(3):
                gx = int((340 + g * 190 + elapsed * 24) % BASE_WIDTH)
                gy = int(170 + g * 24 + math.sin(elapsed * 4.0 + g) * 6)
                pygame.draw.arc(self.canvas, (45, 28, 56), (gx, gy, 16, 10), 0.2, 2.9, 2)
                pygame.draw.arc(self.canvas, (45, 28, 56), (gx + 14, gy, 16, 10), 0.2, 2.9, 2)

            for row in range(7):
                wy = 474 + row * 16
                w = 128 - row * 12 + int(math.sin(elapsed * 3.0 + row) * 12)
                wx = int(BASE_WIDTH // 2 - w // 2 + math.sin(elapsed * 2.0 + row) * 8)
                pygame.draw.line(self.canvas, (242, 138, 76), (wx, wy), (wx + w, wy), 3)

        elif sid == "SKADAR":
            bridge_x = int(140 + parallax)
            pygame.draw.rect(self.canvas, (66, 72, 80), (bridge_x, 428, 310, 28))
            for arch in range(3):
                pygame.draw.circle(
                    self.canvas, (36, 98, 102), (bridge_x + 56 + arch * 96, 458), 28
                )
            boat_x = int(680 + math.sin(elapsed * 0.45) * 70 + parallax)
            pygame.draw.polygon(
                self.canvas,
                (56, 36, 24),
                [(boat_x - 48, 494), (boat_x + 48, 494), (boat_x + 32, 508), (boat_x - 32, 508)],
            )
            for rx in (45, 58, 72, 1195, 1210, 1225):
                sway = int(math.sin(elapsed * 2.6 + rx) * 4)
                pygame.draw.line(self.canvas, (42, 108, 62), (rx, 588), (rx + sway, 518), 3)
            for lx, ly in ((210, 536), (275, 554), (940, 532), (1020, 556), (1085, 540)):
                pygame.draw.ellipse(self.canvas, (44, 134, 74), (lx, ly, 32, 11))
                pygame.draw.circle(self.canvas, (250, 238, 220), (lx + 16, ly + 3), 3)

        elif sid == "DURMITOR":
            for tx in range(-20, BASE_WIDTH + 40, 44):
                px = int(tx + parallax * 1.2)
                h = 68 + (tx % 33)
                pygame.draw.polygon(
                    self.canvas,
                    (18, 46, 36),
                    [(px, 458), (px + 20, 458 - h), (px + 40, 458)],
                )
                pygame.draw.polygon(
                    self.canvas,
                    (26, 62, 48),
                    [(px + 4, 458 - h * 0.35), (px + 20, 458 - h), (px + 36, 458 - h * 0.35)],
                )
            hut_x = int(175 + parallax)
            pygame.draw.rect(self.canvas, (52, 34, 24), (hut_x, 434, 38, 24))
            pygame.draw.polygon(
                self.canvas, (224, 234, 246), [(hut_x - 6, 434), (hut_x + 19, 418), (hut_x + 44, 434)]
            )
            pygame.draw.rect(self.canvas, (255, 206, 98), (hut_x + 14, 442, 8, 8))

            for row in range(6):
                wy = 476 + row * 18
                wx = int(380 + math.sin(elapsed * 1.8 + row) * 28)
                pygame.draw.line(self.canvas, (62, 122, 146), (wx, wy), (wx + 180, wy), 3)

        elif sid == "CITY_KVART":
            neon1_x = int(285 + parallax)
            pygame.draw.rect(self.canvas, (226, 52, 98), (neon1_x, 432, 118, 28), 3)
            lbl1 = self.font_small.render("CAFE BAR", True, (255, 120, 160))
            self.canvas.blit(lbl1, (neon1_x + 14, 437))

            neon2_x = int(780 + parallax)
            pygame.draw.rect(self.canvas, (52, 216, 240), (neon2_x, 424, 136, 28), 3)
            lbl2 = self.font_small.render("DOJO PG", True, (130, 242, 255))
            self.canvas.blit(lbl2, (neon2_x + 26, 429))

            car_x = int((elapsed * 165) % (BASE_WIDTH + 120) - 60)
            pygame.draw.ellipse(self.canvas, (255, 70, 70), (car_x, 568, 16, 6))
            pygame.draw.ellipse(self.canvas, (255, 240, 180), (car_x + 38, 568, 18, 6))

            for lx in (190, 640, 1090):
                lamp_x = int(lx + parallax * 1.1)
                pygame.draw.rect(self.canvas, (58, 66, 88), (lamp_x - 3, 396, 6, 194))
                glow = pygame.Surface((120, 190), pygame.SRCALPHA)
                pygame.draw.polygon(
                    glow, (255, 224, 130, 22), [(60, 0), (0, 190), (120, 190)]
                )
                self.canvas.blit(glow, (lamp_x - 60, 396))
                pygame.draw.circle(self.canvas, (255, 232, 150), (lamp_x, 392), 9)

        pygame.draw.rect(
            self.canvas, st["floor_base"], (0, FLOOR_Y, BASE_WIDTH, BASE_HEIGHT - FLOOR_Y)
        )
        pygame.draw.line(
            self.canvas, st["floor_trim"], (0, FLOOR_Y), (BASE_WIDTH, FLOOR_Y), 5
        )
        for px in range(40, BASE_WIDTH, 96):
            pygame.draw.line(
                self.canvas, st["floor_trim"], (px, FLOOR_Y + 5), (px - 20, BASE_HEIGHT), 2
            )

    def _draw_hud(
        self,
        p1: Fighter,
        p2: Fighter,
        round_timer: float,
        mode_text: str,
        audio_label: str,
        belt_name: str = "",
    ) -> None:
        pygame.draw.rect(self.canvas, PALETTE["hud_bg"], (0, 0, BASE_WIDTH, 76))
        pygame.draw.line(self.canvas, PALETTE["hud_border"], (0, 76), (BASE_WIDTH, 76), 3)

        p1_title = f"{p1.name} [{belt_name}]" if belt_name else p1.name
        p1_lbl = self.font_med.render(p1_title, True, PALETTE["text_gold"])
        self.canvas.blit(p1_lbl, (32, 10))
        self._draw_point_orbs(32, 44, p1.score, PALETTE["p1_suit"])

        p2_lbl = self.font_med.render(p2.name, True, PALETTE["text_light"])
        self.canvas.blit(p2_lbl, (BASE_WIDTH - 32 - p2_lbl.get_width(), 10))
        self._draw_point_orbs(
            BASE_WIDTH - 32 - int(POINTS_TO_WIN) * 34, 44, p2.score, PALETTE["p2_belt"]
        )

        sec = max(0, int(math.ceil(round_timer)))
        timer_surf = self.font_large.render(f"{sec:02d}", True, PALETTE["text_gold"])
        self.canvas.blit(timer_surf, (BASE_WIDTH // 2 - timer_surf.get_width() // 2, 16))

        stage_short = self.current_stage["short_name"]
        status = (
            f"{mode_text}  |  {stage_short}  |  [B] STAGE  |  [M] {audio_label}  |  [F1] MOVES  |  [F2] HITBOXES"
        )
        st_surf = self.font_small.render(status, True, PALETTE["text_dim"])
        self.canvas.blit(
            st_surf, (BASE_WIDTH // 2 - st_surf.get_width() // 2, BASE_HEIGHT - 28)
        )

    def _draw_point_orbs(
        self, x: int, y: int, score: float, fill_color: tuple[int, int, int]
    ) -> None:
        total = int(POINTS_TO_WIN)
        for i in range(total):
            cx = x + i * 34 + 12
            pygame.draw.circle(self.canvas, (55, 58, 74), (cx, y + 10), 11)
            if score >= i + 1.0:
                pygame.draw.circle(self.canvas, fill_color, (cx, y + 10), 9)
            elif score >= i + 0.5:
                pygame.draw.rect(self.canvas, fill_color, (cx - 9, y + 1, 9, 18))
            pygame.draw.circle(self.canvas, PALETTE["hud_border"], (cx, y + 10), 11, 2)

    def render_fight(
        self,
        target: pygame.Surface,
        p1: Fighter,
        p2: Fighter,
        round_timer: float,
        elapsed: float,
        mode_text: str,
        audio_label: str,
        belt_name: str = "",
        show_help: bool = False,
        show_hitboxes: bool = False,
    ) -> None:
        self._draw_arena(p1, p2, elapsed)

        mid_x = (p1.x + p2.x) * 0.5
        gaze = 1 if mid_x > BASE_WIDTH * 0.5 + 30 else (-1 if mid_x < BASE_WIDTH * 0.5 - 30 else 0)
        render_referee_hd(
            self.canvas,
            x=BASE_WIDTH // 2,
            y=FLOOR_Y - 12,
            gaze_dir=gaze,
            call_state=self.ref_state,
            callout_text=self.ref_callout,
            elapsed=elapsed,
            font_small=self.font_small,
        )

        for f in (p1, p2):
            shadow_w = 68 if f.on_ground else max(28, int(68 - (FLOOR_Y - f.y) * 0.14))
            pygame.draw.ellipse(
                self.canvas,
                (18, 16, 20),
                (int(f.x) - shadow_w // 2, FLOOR_Y - 5, shadow_w, 12),
            )

        render_fighter_hd(self.canvas, p1, is_reflection=True)
        render_fighter_hd(self.canvas, p2, is_reflection=True)
        render_fighter_hd(self.canvas, p1, is_reflection=False)
        render_fighter_hd(self.canvas, p2, is_reflection=False)

        if show_hitboxes:
            for f in (p1, p2):
                pygame.draw.rect(self.canvas, (80, 230, 120), f.get_hurtbox(), 2)
                hb = f.get_active_hitbox()
                if hb:
                    pygame.draw.rect(self.canvas, (255, 70, 70), hb, 3)

        for p in self.particles:
            pygame.draw.rect(
                self.canvas, p.color, (int(p.x), int(p.y), p.size, p.size)
            )

        self._draw_hud(p1, p2, round_timer, mode_text, audio_label, belt_name=belt_name)

        if self.banner_timer > 0 and self.banner_text:
            box = pygame.Surface((740, 102), pygame.SRCALPHA)
            box.fill((12, 12, 24, 218))
            pygame.draw.rect(box, PALETTE["hud_border"], (0, 0, 740, 102), 3)
            t1 = self.font_large.render(self.banner_text, True, PALETTE["text_gold"])
            box.blit(t1, (370 - t1.get_width() // 2, 14))
            if self.banner_subtext:
                t2 = self.font_small.render(
                    self.banner_subtext, True, PALETTE["text_light"]
                )
                box.blit(t2, (370 - t2.get_width() // 2, 62))
            self.canvas.blit(box, (BASE_WIDTH // 2 - 370, 168))

        if show_help:
            self._draw_help_overlay()

        self._blit_scaled(target)

    def render_bonus(
        self,
        target: pygame.Surface,
        p1: Fighter,
        bonus: BonusBallChallenge,
        elapsed: float,
        audio_label: str,
    ) -> None:
        self._draw_arena(p1, p1, elapsed)

        pygame.draw.ellipse(
            self.canvas, (18, 16, 20), (int(p1.x) - 34, FLOOR_Y - 5, 68, 12)
        )
        render_fighter_hd(self.canvas, p1, is_reflection=True)
        render_fighter_hd(self.canvas, p1, is_reflection=False)

        bonus.draw_balls(self.canvas)

        for p in self.particles:
            pygame.draw.rect(
                self.canvas, p.color, (int(p.x), int(p.y), p.size, p.size)
            )

        pygame.draw.rect(self.canvas, PALETTE["hud_bg"], (0, 0, BASE_WIDTH, 76))
        pygame.draw.line(self.canvas, PALETTE["hud_border"], (0, 76), (BASE_WIDTH, 76), 3)

        b_title = self.font_med.render("BONUS ROUND: IK+ BALL DEFLECT", True, PALETTE["text_gold"])
        self.canvas.blit(b_title, (32, 22))

        score_txt = self.font_med.render(
            f"DEFLECTED: {bonus.deflected_count}   |   MISSED: {bonus.missed_count}",
            True,
            PALETTE["text_light"],
        )
        self.canvas.blit(score_txt, (BASE_WIDTH - 32 - score_txt.get_width(), 22))

        sec = max(0, int(math.ceil(bonus.timer)))
        timer_surf = self.font_large.render(f"{sec:02d}", True, PALETTE["text_gold"])
        self.canvas.blit(timer_surf, (BASE_WIDTH // 2 - timer_surf.get_width() // 2, 16))

        hint = (
            f"HOLD LEFT/RIGHT = HIGH GUARD   |   DOWN + LEFT/RIGHT = LOW GUARD   |   [M] {audio_label}"
        )
        h_surf = self.font_small.render(hint, True, PALETTE["text_dim"])
        self.canvas.blit(h_surf, (BASE_WIDTH // 2 - h_surf.get_width() // 2, BASE_HEIGHT - 28))

        if self.banner_timer > 0 and self.banner_text:
            box = pygame.Surface((740, 102), pygame.SRCALPHA)
            box.fill((12, 12, 24, 218))
            pygame.draw.rect(box, PALETTE["hud_border"], (0, 0, 740, 102), 3)
            t1 = self.font_large.render(self.banner_text, True, PALETTE["text_gold"])
            box.blit(t1, (370 - t1.get_width() // 2, 14))
            if self.banner_subtext:
                t2 = self.font_small.render(
                    self.banner_subtext, True, PALETTE["text_light"]
                )
                box.blit(t2, (370 - t2.get_width() // 2, 62))
            self.canvas.blit(box, (BASE_WIDTH // 2 - 370, 168))

        self._blit_scaled(target)

    def _draw_help_overlay(self) -> None:
        overlay = pygame.Surface((1080, 480), pygame.SRCALPHA)
        overlay.fill((10, 12, 24, 238))
        pygame.draw.rect(overlay, PALETTE["hud_border"], (0, 0, 1080, 480), 3)

        lines = [
            "KUNGFU MONTENEGRO - CONTROLS & IK 8-WAY MOVE LIST (PAUSED)",
            "---------------------------------------------------------------------------",
            "PLAYER 1 (Arrows/Pad1): Arrows/Stick Move | SPACE/Z/BtnA = Fire | X/BtnB = Kick",
            "PLAYER 2 (WASD/Pad2):   W/A/S/D Move      | F/BtnA = Fire       | G/BtnB = Kick",
            "ACROBATICS:             Up + Forward = Front Somersault (Switch Sides)",
            "                        Up + Back    = Backflip Retreat",
            "IK 8-WAY FIRE:          Fire = Jab (0.5)   |  Fwd + Fire = Dragon Palm (1.0)",
            "                        Up + Fwd + Fire = Rising Diagonal Punch (1.0, Knockdown)",
            "                        Back + Fire = Reverse Back Kick (1.0, Hits Behind!)",
            "KICKS & GUARD:          Kick = Side Kick | Fwd+Kick = Head Kick | Dn+Kick = Sweep",
            "                        Neutral/Back = High Guard | Down = Low Guard | [F1] Resume",
        ]
        for idx, line in enumerate(lines):
            color = PALETTE["text_gold"] if idx == 0 else PALETTE["text_light"]
            surf = self.font_small.render(line, True, color)
            overlay.blit(surf, (28, 24 + idx * 39))

        self.canvas.blit(overlay, (BASE_WIDTH // 2 - 540, 116))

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
        outfit_name: str = "DRAGON YELLOW",
        pad_label: str = "NO PAD",
    ) -> None:
        self._draw_arena(p1, p2, elapsed)
        render_referee_hd(
            self.canvas,
            x=BASE_WIDTH // 2,
            y=FLOOR_Y - 12,
            gaze_dir=0,
            call_state="IDLE",
            callout_text="",
            elapsed=elapsed,
            font_small=self.font_small,
        )
        render_fighter_hd(self.canvas, p1, is_reflection=False)
        render_fighter_hd(self.canvas, p2, is_reflection=False)

        panel = pygame.Surface((960, 536), pygame.SRCALPHA)
        panel.fill((10, 12, 24, 224))
        pygame.draw.rect(panel, PALETTE["hud_border"], (0, 0, 960, 536), 3)

        title = self.font_title.render(GAME_TITLE, True, PALETTE["text_gold"])
        sub = self.font_small.render(
            f"{GAME_SUBTITLE}  v{VERSION}", True, PALETTE["text_light"]
        )
        panel.blit(title, (480 - title.get_width() // 2, 16))
        panel.blit(sub, (480 - sub.get_width() // 2, 74))

        for idx, item in enumerate(menu_items):
            is_sel = idx == selected_idx
            prefix = "> " if is_sel else "  "
            color = PALETTE["text_gold"] if is_sel else PALETTE["text_light"]
            lbl = self.font_med.render(prefix + item, True, color)
            panel.blit(lbl, (130, 112 + idx * 37))

        stage_line = f"< ARENA: {self.current_stage['name']} >"
        st_lbl = self.font_small.render(stage_line, True, (125, 225, 255))
        panel.blit(st_lbl, (480 - st_lbl.get_width() // 2, 356))

        outfit_line = f"[C] P1 OUTFIT: {outfit_name}   |   GAMEPAD: {pad_label}"
        out_lbl = self.font_small.render(outfit_line, True, (145, 245, 175))
        panel.blit(out_lbl, (480 - out_lbl.get_width() // 2, 394))

        ctrl_hint = "P1: ARROWS/PAD + SPACE/Z (Fire) + X (Kick)  |  P2: WASD + F/G  |  [F1] MOVES"
        ch_lbl = self.font_small.render(ctrl_hint, True, PALETTE["text_gold"])
        panel.blit(ch_lbl, (480 - ch_lbl.get_width() // 2, 434))

        foot = self.font_small.render(
            f"[UP/DN] Mode  [LT/RT] Arena  [ENTER] Start  [R] {res_label}  [M] {audio_label}",
            True,
            PALETTE["text_dim"],
        )
        panel.blit(foot, (480 - foot.get_width() // 2, 476))

        self.canvas.blit(panel, (BASE_WIDTH // 2 - 480, 62))
        self._blit_scaled(target)

    def _blit_scaled(self, target: pygame.Surface) -> None:
        if target.get_size() == (BASE_WIDTH, BASE_HEIGHT):
            out = self.canvas
        else:
            out = pygame.transform.smoothscale(self.canvas, target.get_size())
        ox, oy = 0, 0
        if self.shake_timer > 0:
            mag = int(self.shake_intensity)
            ox = random.randint(-mag, mag)
            oy = random.randint(-mag, mag)
        target.blit(out, (ox, oy))
