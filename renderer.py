"""
Native 1280x720 HD 16-bit retro arcade renderer for KungFu Montenegro v1.1.2.
Loads high-detail 16-bit pixel-art backgrounds from assets/stages/ with smooth
horizontal camera parallax (falling back seamlessly to procedural backdrops if
external stage images are absent), and renders realistic 1:7 proportional HD
fighters, the Montenegrin folk-costume Referee, ball-deflection bonus round, and HUD.
"""

from __future__ import annotations

import math
import os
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
    resource_path,
)
from fighter import Fighter
from sprites import render_fighter_hd, render_referee_hd

PARALLAX_PAD = 80  # Total width = 1280 + 80 = 1360px for smooth horizontal pan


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

    def __init__(self, progress_cb=None) -> None:
        self.canvas = pygame.Surface((BASE_WIDTH, BASE_HEIGHT))
        self.stage_index = 0
        self.stage_backdrops: list[pygame.Surface | None] = [None] * len(STAGES)
        if progress_cb is not None:
            progress_cb(0.45, f"LOADING ARENA: {STAGES[0]['short_name']}...")
        self.stage_backdrops[0] = self._load_or_build_stage_backdrop(0)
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

    def _get_stage_backdrop(self, idx: int) -> pygame.Surface:
        i = idx % len(STAGES)
        bd = self.stage_backdrops[i]
        if bd is None:
            bd = self._load_or_build_stage_backdrop(i)
            self.stage_backdrops[i] = bd
        return bd

    def set_stage(self, idx: int) -> None:
        self.stage_index = idx % len(STAGES)
        self._get_stage_backdrop(self.stage_index)

    def cycle_stage(self) -> dict:
        self.set_stage(self.stage_index + 1)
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

    def _load_or_build_stage_backdrop(self, idx: int) -> pygame.Surface:
        """
        Attempt to load custom 16-bit retro stage artwork from assets/stages/.
        Supports .png, .jpg, and .jpeg extensions. Falls back to procedural
        1280x720 artwork if image files are not present.
        """
        st = STAGES[idx]
        stem = st["asset_stem"]
        target_w = BASE_WIDTH + PARALLAX_PAD
        for ext in (".png", ".jpg", ".jpeg"):
            candidate = resource_path(os.path.join("assets", "stages", stem + ext))
            if os.path.isfile(candidate):
                try:
                    raw = pygame.image.load(candidate)
                    if pygame.display.get_surface() is not None:
                        raw = raw.convert()
                    scaled = pygame.transform.smoothscale(raw, (target_w, BASE_HEIGHT))
                    return scaled
                except pygame.error:
                    pass
        return self._build_procedural_backdrop(idx, target_w)

    def _build_procedural_backdrop(self, idx: int, width: int) -> pygame.Surface:
        st = STAGES[idx]
        surf = pygame.Surface((width, BASE_HEIGHT))
        horizon_y = 480

        for y in range(horizon_y):
            ratio = y / float(horizon_y)
            if ratio < 0.55:
                c = self._lerp_color(st["sky_top"], st["sky_mid"], ratio / 0.55)
            else:
                c = self._lerp_color(st["sky_mid"], st["sky_low"], (ratio - 0.55) / 0.45)
            pygame.draw.line(surf, c, (0, y), (width, y))

        sid = st["id"]
        if sid == "JADRAN":
            pygame.draw.circle(surf, (255, 140, 68), (width // 2, 340), 108)
            pygame.draw.circle(surf, (255, 242, 170), (width // 2, 340), 66)
            ridge = [
                (0, 474), (0, 380), (180, 320), (380, 386),
                (560, 336), (800, 398), (1040, 314), (1240, 366),
                (width, 342), (width, 474),
            ]
            pygame.draw.polygon(surf, (38, 24, 58), ridge)
            for wy in range(474, FLOOR_Y):
                t = (wy - 474) / float(FLOOR_Y - 474)
                sc = self._lerp_color((32, 54, 96), (18, 32, 64), t)
                pygame.draw.line(surf, sc, (0, wy), (width, wy))

        elif sid == "SKADAR":
            pygame.draw.circle(surf, (252, 244, 210), (1000, 234), 48)
            pygame.draw.polygon(surf, (34, 76, 64), [(260, 470), (400, 336), (550, 470)])
            pygame.draw.polygon(surf, (38, 84, 66), [(750, 470), (895, 322), (1050, 470)])
            for wy in range(470, FLOOR_Y):
                t = (wy - 470) / float(FLOOR_Y - 470)
                lc = self._lerp_color((36, 98, 102), (22, 66, 74), t)
                pygame.draw.line(surf, lc, (0, wy), (width, wy))

        elif sid == "DURMITOR":
            pygame.draw.circle(surf, (238, 244, 255), (310, 194), 38)
            peaks = [
                (0, 470), (100, 308), (230, 366), (395, 216),
                (520, 328), (680, 184), (830, 322), (985, 232),
                (1150, 344), (width, 276), (width, 470),
            ]
            pygame.draw.polygon(surf, (48, 64, 92), peaks)
            for wy in range(470, FLOOR_Y):
                t = (wy - 470) / float(FLOOR_Y - 470)
                wc = self._lerp_color((20, 56, 72), (12, 36, 48), t)
                pygame.draw.line(surf, wc, (0, wy), (width, wy))

        elif sid == "CITY_KVART":
            buildings = [
                (30, 258, 198, 368, (22, 26, 44)),
                (250, 208, 230, 418, (28, 32, 54)),
                (510, 270, 208, 356, (20, 24, 42)),
                (748, 198, 248, 428, (26, 30, 52)),
                (1024, 238, 290, 388, (22, 26, 46)),
            ]
            for bx, by, bw, bh, bcol in buildings:
                pygame.draw.rect(surf, bcol, (bx, by, bw, bh))
                pygame.draw.rect(surf, (52, 60, 94), (bx, by, bw, bh), 2)

        elif sid == "KOTOR":
            # Steep fjord peaks of Boka Kotorska + bay water + stone fortress walls
            fjord = [
                (0, 474), (0, 170), (240, 230), (470, 390),
                (670, 440), (880, 360), (1100, 195), (width, 150), (width, 474),
            ]
            pygame.draw.polygon(surf, (42, 54, 72), fjord)
            pygame.draw.polygon(surf, (88, 86, 82), [(80, 474), (160, 380), (420, 415), (470, 474)])
            for wy in range(474, FLOOR_Y):
                t = (wy - 474) / float(FLOOR_Y - 474)
                bc = self._lerp_color((28, 72, 114), (16, 44, 76), t)
                pygame.draw.line(surf, bc, (0, wy), (width, wy))

        elif sid == "ULCINJ":
            # Warm southern Adriatic sunset + Old Town battlements + sandy coast
            pygame.draw.circle(surf, (255, 196, 102), (960, 330), 82)
            pygame.draw.polygon(surf, (78, 56, 52), [(0, 474), (0, 330), (290, 345), (360, 474)])
            for bx in range(20, 280, 44):
                pygame.draw.rect(surf, (96, 70, 62), (bx, 312, 24, 22))
            for wy in range(474, FLOOR_Y):
                t = (wy - 474) / float(FLOOR_Y - 474)
                uc = self._lerp_color((52, 92, 126), (176, 134, 86), t)
                pygame.draw.line(surf, uc, (0, wy), (width, wy))

        elif sid == "LOVCEN":
            # Karst mountain ridge + Njegos Mausoleum silhouette above Cetinje
            karst = [
                (0, 474), (150, 330), (380, 355), (640, 210),
                (900, 340), (1120, 290), (width, 360), (width, 474),
            ]
            pygame.draw.polygon(surf, (86, 90, 102), karst)
            pygame.draw.rect(surf, (58, 60, 70), (602, 182, 76, 32))
            pygame.draw.polygon(surf, (66, 70, 82), [(594, 182), (640, 162), (686, 182)])
            for wy in range(474, FLOOR_Y):
                t = (wy - 474) / float(FLOOR_Y - 474)
                kc = self._lerp_color((88, 92, 98), (62, 66, 72), t)
                pygame.draw.line(surf, kc, (0, wy), (width, wy))

        elif sid == "PROKLETIJE":
            # Jagged limestone peaks of Prokletije & Komovi + pine valley
            peaks = [
                (0, 474), (120, 250), (260, 340), (410, 156),
                (560, 310), (740, 148), (920, 318), (1110, 192),
                (width, 280), (width, 474),
            ]
            pygame.draw.polygon(surf, (54, 68, 90), peaks)
            pygame.draw.polygon(surf, (226, 236, 246), [(382, 198), (410, 156), (442, 202)])
            pygame.draw.polygon(surf, (226, 236, 246), [(712, 196), (740, 148), (772, 198)])
            for wy in range(474, FLOOR_Y):
                t = (wy - 474) / float(FLOOR_Y - 474)
                pc = self._lerp_color((32, 66, 52), (22, 46, 38), t)
                pygame.draw.line(surf, pc, (0, wy), (width, wy))

        pygame.draw.rect(
            surf, st["floor_base"], (0, FLOOR_Y, width, BASE_HEIGHT - FLOOR_Y)
        )
        pygame.draw.line(
            surf, st["floor_trim"], (0, FLOOR_Y), (width, FLOOR_Y), 5
        )
        return surf

    def _draw_arena(self, p1: Fighter, p2: Fighter, elapsed: float) -> None:
        mid_x = (p1.x + p2.x) * 0.5
        norm = max(-1.0, min(1.0, (mid_x - BASE_WIDTH * 0.5) / (BASE_WIDTH * 0.5)))
        offset_x = int(-PARALLAX_PAD * 0.5 - norm * (PARALLAX_PAD * 0.45))
        self.canvas.blit(self._get_stage_backdrop(self.stage_index), (offset_x, 0))

    def _draw_hud(
        self,
        p1: Fighter,
        p2: Fighter,
        round_timer: float,
        mode_text: str,
        audio_label: str,
        belt_name: str = "",
        run_points: int = 0,
        best_points: int = 0,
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
        self.canvas.blit(timer_surf, (BASE_WIDTH // 2 - timer_surf.get_width() // 2, 8))
        pts_line = f"PTS {run_points}  |  BEST {max(run_points, best_points)}"
        pts_surf = self.font_small.render(pts_line, True, (145, 245, 175))
        self.canvas.blit(pts_surf, (BASE_WIDTH // 2 - pts_surf.get_width() // 2, 50))

        # Subtle dark pill behind bottom status text for readability over any scenic image
        stage_short = self.current_stage["short_name"]
        status = (
            f"{mode_text}  |  {stage_short}  |  [B] STAGE  |  [M] {audio_label}  |  [F1] MOVES  |  [F2] HITBOXES"
        )
        st_surf = self.font_small.render(status, True, PALETTE["text_light"])
        pill_w = st_surf.get_width() + 28
        pill = pygame.Surface((pill_w, 26), pygame.SRCALPHA)
        pill.fill((10, 12, 22, 185))
        self.canvas.blit(pill, (BASE_WIDTH // 2 - pill_w // 2, BASE_HEIGHT - 30))
        self.canvas.blit(
            st_surf, (BASE_WIDTH // 2 - st_surf.get_width() // 2, BASE_HEIGHT - 27)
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
        run_points: int = 0,
        best_points: int = 0,
        show_help: bool = False,
        show_hitboxes: bool = False,
        practice_session=None,
    ) -> None:
        self._draw_arena(p1, p2, elapsed)

        mid_x = (p1.x + p2.x) * 0.5
        gaze = 1 if mid_x > BASE_WIDTH * 0.5 + 30 else (-1 if mid_x < BASE_WIDTH * 0.5 - 30 else 0)
        render_referee_hd(
            self.canvas,
            x=BASE_WIDTH // 2,
            y=FLOOR_Y - 14,
            gaze_dir=gaze,
            call_state=self.ref_state,
            callout_text=self.ref_callout,
            elapsed=elapsed,
            font_small=self.font_small,
        )

        for f in (p1, p2):
            shadow_w = 74 if f.on_ground else max(30, int(74 - (FLOOR_Y - f.y) * 0.14))
            sh_surf = pygame.Surface((shadow_w, 14), pygame.SRCALPHA)
            pygame.draw.ellipse(sh_surf, (10, 10, 16, 155), (0, 0, shadow_w, 14))
            self.canvas.blit(sh_surf, (int(f.x) - shadow_w // 2, FLOOR_Y - 6))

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

        self._draw_hud(
            p1,
            p2,
            round_timer,
            mode_text,
            audio_label,
            belt_name=belt_name,
            run_points=run_points,
            best_points=best_points,
        )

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

        if practice_session is not None:
            practice_session.render_overlay(self.canvas, self.font_med, self.font_small)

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

        sh_surf = pygame.Surface((74, 14), pygame.SRCALPHA)
        pygame.draw.ellipse(sh_surf, (10, 10, 16, 155), (0, 0, 74, 14))
        self.canvas.blit(sh_surf, (int(p1.x) - 37, FLOOR_Y - 6))
        render_fighter_hd(self.canvas, p1, is_reflection=True)
        render_fighter_hd(self.canvas, p1, is_reflection=False)

        bonus.draw_balls(self.canvas)

        for p in self.particles:
            pygame.draw.rect(
                self.canvas, p.color, (int(p.x), int(p.y), p.size, p.size)
            )

        pygame.draw.rect(self.canvas, PALETTE["hud_bg"], (0, 0, BASE_WIDTH, 76))
        pygame.draw.line(self.canvas, PALETTE["hud_border"], (0, 76), (BASE_WIDTH, 76), 3)

        b_title = self.font_med.render("BONUS ROUND: BALL DEFLECT", True, PALETTE["text_gold"])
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
        h_surf = self.font_small.render(hint, True, PALETTE["text_light"])
        pill_w = h_surf.get_width() + 28
        pill = pygame.Surface((pill_w, 26), pygame.SRCALPHA)
        pill.fill((10, 12, 22, 185))
        self.canvas.blit(pill, (BASE_WIDTH // 2 - pill_w // 2, BASE_HEIGHT - 30))
        self.canvas.blit(h_surf, (BASE_WIDTH // 2 - h_surf.get_width() // 2, BASE_HEIGHT - 27))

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
            "KUNGFU MONTENEGRO - CONTROLS & 8-WAY ARCADE MOVE LIST (PAUSED)",
            "---------------------------------------------------------------------------",
            "PLAYER 1 (Arrows/Pad1): Arrows/Stick Move | SPACE/Z/BtnA = Fire | X/BtnB = Kick",
            "PLAYER 2 (WASD/Pad2):   W/A/S/D Move      | F/BtnA = Fire       | G/BtnB = Kick",
            "ACROBATICS:             Up + Forward = Front Somersault (Switch Sides)",
            "                        Up + Back    = Backflip Retreat",
            "8-WAY FIRE:              Fire = Jab (0.5)   |  Fwd + Fire = Dragon Palm (1.0)",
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
        fighter_label: str = "LEE [M]",
        best_summary: str = "",
    ) -> None:
        self._draw_arena(p1, p2, elapsed)
        render_referee_hd(
            self.canvas,
            x=BASE_WIDTH // 2,
            y=FLOOR_Y - 14,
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
            panel.blit(lbl, (130, 108 + idx * 34))

        stage_line = f"< ARENA: {self.current_stage['name']} >"
        st_lbl = self.font_small.render(stage_line, True, (125, 225, 255))
        panel.blit(st_lbl, (480 - st_lbl.get_width() // 2, 356))

        outfit_line = f"[G] {fighter_label}  |  [C] {outfit_name}  |  PAD: {pad_label}"
        out_lbl = self.font_small.render(outfit_line, True, (145, 245, 175))
        panel.blit(out_lbl, (480 - out_lbl.get_width() // 2, 394))

        ctrl_hint = "P1: ARROWS/PAD + SPACE/Z (Fire) + X (Kick)  |  P2: WASD + F/G  |  [F1] MOVES"
        ch_lbl = self.font_small.render(ctrl_hint, True, PALETTE["text_gold"])
        panel.blit(ch_lbl, (480 - ch_lbl.get_width() // 2, 434))

        if best_summary:
            bs_lbl = self.font_small.render(best_summary, True, (255, 224, 110))
            panel.blit(bs_lbl, (480 - bs_lbl.get_width() // 2, 466))

        foot = self.font_small.render(
            f"[UP/DN] Mode  [LT/RT] Arena  [ENTER] Start  [R] {res_label}  [M] {audio_label}",
            True,
            PALETTE["text_dim"],
        )
        panel.blit(foot, (480 - foot.get_width() // 2, 496))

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
