"""
Main entry point and state machine for KungFu Montenegro (kungfu-me) v1.1.0.
Features an immediate startup splash screen with progress indicator, persistent
high scores, looping 8-stage Montenegro Tour cycles with belt promotions and
escalating AI difficulty, and 16-bit Neo-Geo visuals and audio.
"""

from __future__ import annotations

import os
import sys
import pygame

from audio import RetroSoundEngine
from bonus import BonusBallChallenge
from config import (
    BASE_WIDTH,
    DIFFICULTY_LEVELS,
    FIGHTER_OUTFITS,
    FPS,
    GAME_TITLE,
    MOVES,
    PALETTE,
    PLAYER_CHARACTERS,
    POINTS_TO_WIN,
    ROUND_TIME_SECONDS,
    SINGLE_DUEL_PROFILES,
    STAGES,
    TOUR_LADDER,
    WINDOW_RESOLUTIONS,
    get_belt_for_cycle,
    resource_path,
)
from fighter import Fighter
from gamepad import GamepadManager
from practice import PracticeSession
from renderer import ArcadeRenderer
from scores import ScoreTracker
from sprites import preload_sprites


class KungFuMontenegroGame:
    """Coordinates Splash Startup, Menu, Looping Tour Cycles, Bonus Round, and Duels."""

    def __init__(self, headless: bool = False, scores_path: str | None = None) -> None:
        self.headless = headless
        if headless:
            os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
            os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

        pygame.init()
        self.res_index = 0
        for icon_rel in ("assets/icon.png", "docs/kungfu-me-icon.png"):
            ic_path = resource_path(icon_rel)
            if os.path.isfile(ic_path):
                try:
                    pygame.display.set_icon(pygame.image.load(ic_path))
                    break
                except pygame.error:
                    pass
        self.screen = pygame.display.set_mode(WINDOW_RESOLUTIONS[self.res_index])
        pygame.display.set_caption(GAME_TITLE)
        self.clock = pygame.time.Clock()

        self._splash_surface: pygame.Surface | None = self._load_splash_surface()
        self._render_splash(0.08, "INITIALIZING ENGINE...")

        self.scores = ScoreTracker(path=scores_path)
        self.sound = RetroSoundEngine(enabled=not headless)
        self.gamepads = GamepadManager()
        self.bonus = BonusBallChallenge()
        self.practice: PracticeSession | None = None
        self.is_practice_mode = False

        if not headless:
            self._render_splash(0.18, "LOADING FIGHTER & REFEREE SPRITES...")
            preload_sprites()

        self.renderer = ArcadeRenderer(
            progress_cb=None if headless else self._render_splash
        )
        self._render_splash(1.0, "READY!")

        self.state = "MENU"
        self.menu_options = [
            "1P MONTENEGRO TOUR (8 STAGES + BELT CYCLES)",
            "1P SINGLE DUEL - WHITE BELT",
            "1P SINGLE DUEL - BROWN BELT",
            "1P SINGLE DUEL - BLACK BELT",
            "2P LOCAL DUEL (ARROWS / PAD vs WASD)",
            "BONUS ROUND: IK+ BALL DEFLECT",
            "PRACTICE / INTERACTIVE TUTORIAL",
        ]
        self.menu_index = 0
        self.outfit_index = 0
        self.char_index = 0
        self.mode_label = "1P TOUR"
        self.is_tour_mode = False
        self.tour_step = 0
        self.tour_cycle = 1
        self.run_points = 0
        self.pending_bonus_after_pause = False
        self.p1_belt_name = ""

        outfit0 = FIGHTER_OUTFITS[0]
        self.p1 = Fighter(
            name="LEE (P1)",
            x=BASE_WIDTH * 0.34,
            facing=1,
            suit_color=outfit0["suit"],
            shade_color=outfit0["shade"],
            highlight_color=outfit0["highlight"],
            stripe_color=outfit0["stripe"],
            belt_color=outfit0["belt"],
            is_ai=False,
        )
        self.p2 = Fighter(
            name="BOJAN (BAR)",
            x=BASE_WIDTH * 0.66,
            facing=-1,
            suit_color=PALETTE["p2_suit"],
            shade_color=PALETTE["p2_shade"],
            highlight_color=PALETTE["p2_highlight"],
            stripe_color=PALETTE["p2_stripe"],
            belt_color=PALETTE["p2_belt"],
            is_ai=True,
            difficulty="WHITE BELT",
        )

        self.round_timer = ROUND_TIME_SECONDS
        self.pause_timer = 0.0
        self.hitstop_timer = 0.0
        self.elapsed = 0.0
        self.show_help = False
        self.show_hitboxes = False
        self.running = True

    def _load_splash_surface(self) -> pygame.Surface | None:
        if self.headless:
            return None
        for rel in ("assets/splash.png", "assets/splash.jpg", "assets/splash.jpeg"):
            p = resource_path(rel)
            if os.path.isfile(p):
                try:
                    raw = pygame.image.load(p)
                    if pygame.display.get_surface() is not None:
                        raw = raw.convert()
                    return raw
                except pygame.error:
                    pass
        return None

    def _render_splash(self, progress: float, status_text: str) -> None:
        if self.headless or self.screen is None:
            return
        sw, sh = self.screen.get_size()
        if self._splash_surface is not None:
            bg = pygame.transform.smoothscale(self._splash_surface, (sw, sh))
            self.screen.blit(bg, (0, 0))
        else:
            self.screen.fill((12, 14, 26))
            f_title = pygame.font.SysFont("monospace", max(28, sw // 24), bold=True)
            t_lbl = f_title.render(GAME_TITLE, True, PALETTE["text_gold"])
            self.screen.blit(t_lbl, (sw // 2 - t_lbl.get_width() // 2, int(sh * 0.34)))

        bar_w = int(sw * 0.62)
        bar_h = max(18, sh // 36)
        bar_x = (sw - bar_w) // 2
        bar_y = int(sh * 0.88)

        pygame.draw.rect(self.screen, (16, 18, 32), (bar_x, bar_y, bar_w, bar_h), border_radius=6)
        fill_w = max(0, int((bar_w - 6) * max(0.0, min(1.0, progress))))
        if fill_w > 0:
            pygame.draw.rect(
                self.screen,
                PALETTE["text_gold"],
                (bar_x + 3, bar_y + 3, fill_w, bar_h - 6),
                border_radius=4,
            )
        pygame.draw.rect(self.screen, PALETTE["hud_border"], (bar_x, bar_y, bar_w, bar_h), 2, border_radius=6)

        f_stat = pygame.font.SysFont("monospace", max(14, sh // 44), bold=True)
        s_lbl = f_stat.render(status_text, True, PALETTE["text_gold"])
        pill_w = s_lbl.get_width() + 24
        pill = pygame.Surface((pill_w, s_lbl.get_height() + 8), pygame.SRCALPHA)
        pill.fill((10, 12, 22, 195))
        self.screen.blit(pill, (sw // 2 - pill_w // 2, bar_y - s_lbl.get_height() - 14))
        self.screen.blit(s_lbl, (sw // 2 - s_lbl.get_width() // 2, bar_y - s_lbl.get_height() - 10))

        pygame.display.flip()
        pygame.event.pump()

    def _add_run_points(self, pts: int) -> None:
        if self.is_practice_mode or pts <= 0:
            return
        self.run_points += int(pts)
        self.scores.record_progress(
            points=self.run_points,
            cycle=self.tour_cycle if self.is_tour_mode else 1,
            belt=self.p1_belt_name if self.is_tour_mode else "",
        )

    def cycle_resolution(self) -> None:
        self.res_index = (self.res_index + 1) % len(WINDOW_RESOLUTIONS)
        self.screen = pygame.display.set_mode(WINDOW_RESOLUTIONS[self.res_index])
        self.sound.play("menu")

    def cycle_p1_character(self) -> None:
        self.char_index = (self.char_index + 1) % len(PLAYER_CHARACTERS)
        ch = PLAYER_CHARACTERS[self.char_index]
        self.p1.apply_profile(
            name=ch["name"],
            gender=ch["gender"],
            hair_style=ch["hair_style"],
            body_scale=ch["body_scale"],
        )
        self.sound.play("menu")

    def _apply_opponent_profile(self, profile: dict, cycle: int = 1) -> None:
        outfit = FIGHTER_OUTFITS[profile.get("outfit_idx", 1) % len(FIGHTER_OUTFITS)]
        self.p2.apply_profile(
            name=profile.get("cpu_name", self.p2.name),
            gender=profile.get("gender", "M"),
            hair_style=profile.get("hair_style", "auburn"),
            body_scale=profile.get("body_scale", 1.0),
            outfit=outfit,
            ai_style=profile.get("ai_style"),
            cycle=cycle,
        )

    def cycle_p1_outfit(self) -> None:
        self.outfit_index = (self.outfit_index + 1) % len(FIGHTER_OUTFITS)
        o = FIGHTER_OUTFITS[self.outfit_index]
        self.p1.suit_color = o["suit"]
        self.p1.shade_color = o["shade"]
        self.p1.highlight_color = o["highlight"]
        self.p1.stripe_color = o["stripe"]
        self.p1.belt_color = o["belt"]
        self.sound.play("menu")

    def _apply_cycle_belt(self, cycle: int) -> None:
        belt_label, belt_col = get_belt_for_cycle(cycle)
        self.p1_belt_name = belt_label
        self.p1.belt_color = belt_col

    def _configure_tour_stage(self, step: int) -> None:
        entry = TOUR_LADDER[step]
        self.renderer.set_stage(entry["stage_idx"])
        self._apply_cycle_belt(self.tour_cycle)
        self.p1.reset_match()
        self.p2.reset_match()
        self.p2.is_ai = True
        self.p2.difficulty = entry["belt"]
        self._apply_opponent_profile(entry, cycle=self.tour_cycle)
        self.mode_label = f"C{self.tour_cycle} - {step + 1}/{len(TOUR_LADDER)}"
        self.round_timer = ROUND_TIME_SECONDS
        self.state = "FIGHT"
        stage_name = STAGES[entry["stage_idx"]]["short_name"]
        self.renderer.show_banner(
            f"CYCLE {self.tour_cycle} - STAGE {step + 1}: {stage_name}",
            f"VS {entry['cpu_name']} ({self.p1_belt_name})",
            1.6,
        )
        self.renderer.set_referee_call("IDLE", "HAJIME!", 1.1)
        self.sound.play("gong")

    def start_bonus_round(self, from_tour: bool = False) -> None:
        self.is_tour_mode = from_tour
        self.pending_bonus_after_pause = False
        self.bonus.reset()
        self.p1.reset_position()
        self.p1.x = BASE_WIDTH * 0.5
        self.state = "BONUS"
        self.renderer.show_banner(
            "BONUS ROUND: DEFLECT!",
            "LEFT/RIGHT = HIGH GUARD  |  DOWN + L/R = LOW GUARD",
            1.8,
        )
        self.sound.play("gong")
        self.sound.start_music()

    def start_match(self, option_idx: int) -> None:
        self.show_help = False
        self.pending_bonus_after_pause = False
        self.run_points = 0
        self.tour_cycle = 1
        o = FIGHTER_OUTFITS[self.outfit_index]
        if option_idx == 0:
            self.is_tour_mode = True
            self.is_practice_mode = False
            self.practice = None
            self.tour_step = 0
            self.scores.record_progress(points=0, cycle=1, belt=get_belt_for_cycle(1)[0])
            self._configure_tour_stage(0)
            self.sound.start_music()
            return

        if option_idx == 5:
            self.is_tour_mode = False
            self.is_practice_mode = False
            self.practice = None
            self.p1_belt_name = ""
            self.p1.belt_color = o["belt"]
            self.start_bonus_round(from_tour=False)
            return

        if option_idx == 6:
            self.is_tour_mode = False
            self.is_practice_mode = True
            self.practice = PracticeSession(tutorial_enabled=True)
            self.p1_belt_name = ""
            self.p1.belt_color = o["belt"]
            self.p1.reset_match()
            self.p2.reset_match()
            self.p2.is_ai = False
            self.p2.name = "TRAINING DUMMY"
            self.mode_label = "PRACTICE"
            self.round_timer = ROUND_TIME_SECONDS
            self.state = "FIGHT"
            self.renderer.show_banner("PRACTICE DOJO", "[T] TUTORIAL / FREE   [N] NEXT DRILL", 1.5)
            self.renderer.set_referee_call("IDLE", "TRAIN!", 1.0)
            self.sound.play("gong")
            self.sound.start_music()
            return

        self.is_tour_mode = False
        self.is_practice_mode = False
        self.practice = None
        self.p1_belt_name = ""
        self.p1.belt_color = o["belt"]
        self.p1.reset_match()
        self.p2.reset_match()

        if option_idx == 4:
            self.p2.is_ai = False
            self._apply_opponent_profile(
                {
                    "cpu_name": "MARKO (P2)",
                    "gender": "M",
                    "hair_style": "auburn",
                    "body_scale": 1.0,
                    "outfit_idx": 1,
                },
                cycle=1,
            )
            self.mode_label = "2P LOCAL DUEL"
        else:
            belt = list(DIFFICULTY_LEVELS.keys())[option_idx - 1]
            self.p2.is_ai = True
            self.p2.difficulty = belt
            prof = SINGLE_DUEL_PROFILES.get(belt, {"cpu_name": f"CPU ({belt.split()[0]})", "outfit_idx": 1})
            self._apply_opponent_profile(prof, cycle=1)
            self.mode_label = f"1P - {belt}"

        self.round_timer = ROUND_TIME_SECONDS
        self.state = "FIGHT"
        self.renderer.show_banner(
            self.renderer.current_stage["short_name"],
            "FIRST TO 3.0 POINTS WINS",
            1.3,
        )
        self.renderer.set_referee_call("IDLE", "HAJIME!", 1.1)
        self.sound.play("gong")
        self.sound.start_music()

    def _read_p1_controls(self, keys: pygame.key.ScancodeWrapper) -> dict[str, bool]:
        kb = {
            "left": keys[pygame.K_LEFT],
            "right": keys[pygame.K_RIGHT],
            "up": keys[pygame.K_UP],
            "down": keys[pygame.K_DOWN],
            "punch": keys[pygame.K_SPACE] or keys[pygame.K_z],
            "kick": keys[pygame.K_x],
        }
        pad = self.gamepads.read_player_controls(0)
        return {k: kb[k] or pad[k] for k in kb}

    def _read_p2_controls(self, keys: pygame.key.ScancodeWrapper) -> dict[str, bool]:
        kb = {
            "left": keys[pygame.K_a],
            "right": keys[pygame.K_d],
            "up": keys[pygame.K_w],
            "down": keys[pygame.K_s],
            "punch": keys[pygame.K_f],
            "kick": keys[pygame.K_g],
        }
        pad = self.gamepads.read_player_controls(1)
        return {k: kb[k] or pad[k] for k in kb}

    def _handle_match_winner(self, p1_won: bool) -> None:
        if p1_won:
            self.p1.wins += 1
            time_bonus = max(0, int(self.round_timer)) * 10
            perfect_bonus = 500 if self.p2.score == 0.0 else 0
            cycle_mult = self.tour_cycle if self.is_tour_mode else 1
            self._add_run_points((1000 + time_bonus + perfect_bonus) * cycle_mult)

            if self.is_tour_mode:
                if self.tour_step + 1 < len(TOUR_LADDER):
                    completed_step = self.tour_step
                    self.tour_step += 1
                    self.state = "POINT_PAUSE"
                    self.pause_timer = 1.7
                    self.renderer.set_referee_call("WINNER", "STAGE CLEAR!", 1.7)
                    if completed_step in (0, 2, 5):
                        self.pending_bonus_after_pause = True
                        self.renderer.show_banner(
                            f"STAGE CLEARED! (+{(1000 + time_bonus + perfect_bonus) * cycle_mult} PTS)",
                            "NEXT: IK+ BALL DEFLECT BONUS ROUND!",
                            1.7,
                        )
                    else:
                        next_stage = STAGES[TOUR_LADDER[self.tour_step]["stage_idx"]]["short_name"]
                        self.renderer.show_banner(
                            f"STAGE CLEARED! ({self.run_points} PTS)",
                            f"NEXT STOP: {next_stage}",
                            1.7,
                        )
                    self.sound.play("point")
                    return

                # Completed all 8 arenas -> advance to next Tour Cycle and promote belt!
                self.tour_cycle += 1
                self.tour_step = 0
                new_belt, _ = get_belt_for_cycle(self.tour_cycle)
                self._apply_cycle_belt(self.tour_cycle)
                self._add_run_points(2500 * (self.tour_cycle - 1))
                self.state = "POINT_PAUSE"
                self.pause_timer = 2.4
                self.pending_bonus_after_pause = True
                self.renderer.set_referee_call("WINNER", f"NEW RANK: {new_belt}!", 2.4)
                self.renderer.show_banner(
                    f"CYCLE {self.tour_cycle - 1} CLEARED! ({new_belt})",
                    f"STARTING CYCLE {self.tour_cycle} - FASTER RIVALS + BONUS ROUND!",
                    2.4,
                )
                self.sound.play("point")
                self.sound.play("gong")
                return

            banner = f"{self.p1.name} WINS! ({self.run_points} PTS)"
            self.renderer.set_referee_call("WINNER", "WINNER!", 3.2)
        else:
            self.p2.wins += 1
            if self.is_tour_mode:
                banner = f"TOUR OVER - {self.run_points} PTS (CYCLE {self.tour_cycle} / {self.p1_belt_name})"
            else:
                banner = f"{self.p2.name} WINS!"
            self.renderer.set_referee_call("WINNER", "WINNER!", 3.2)

        self.state = "VICTORY"
        self.pause_timer = 3.2
        self.renderer.show_banner(
            banner,
            f"BEST: {self.scores.best_points} PTS (CYCLE {self.scores.best_cycle}) | ENTER: REMATCH",
            3.2,
        )
        self.sound.play("point")
        self.sound.play("gong")

    def resolve_combat(self) -> None:
        hb1 = self.p1.get_active_hitbox()
        hb2 = self.p2.get_active_hitbox()

        if hb1 and hb2 and hb1.colliderect(hb2):
            self.p1.move_has_hit = True
            self.p2.move_has_hit = True
            self.p1.state = "BLOCK"
            self.p2.state = "BLOCK"
            self.p1.state_timer = 0.20
            self.p2.state_timer = 0.20
            self.p1.vx = -self.p1.facing * 180.0
            self.p2.vx = -self.p2.facing * 180.0

            clash_x = (self.p1.x + self.p2.x) * 0.5
            clash_y = min(self.p1.y, self.p2.y) - 108
            self.sound.play("clash")
            self.renderer.spawn_hit_sparks(clash_x, clash_y, 1, blocked=False)
            self.renderer.spawn_hit_sparks(clash_x, clash_y, -1, blocked=False)
            self.renderer.trigger_shake(duration=0.14, intensity=6.5)
            self.renderer.show_banner("CLASH!", "SIMULTANEOUS PARRY", 0.7)
            self.hitstop_timer = 0.045
            return

        for attacker, defender in ((self.p1, self.p2), (self.p2, self.p1)):
            hitbox = attacker.get_active_hitbox()
            if hitbox and hitbox.colliderect(defender.get_hurtbox()):
                attacker.move_has_hit = True
                move_key = attacker.current_move or "JAB"
                move_data = MOVES[move_key]
                outcome = defender.apply_hit(attacker, move_key)

                contact_x = (attacker.x + defender.x) * 0.5
                contact_y = defender.y - 104

                if outcome == "BLOCKED":
                    self.sound.play("block")
                    self.renderer.spawn_hit_sparks(
                        contact_x, contact_y, attacker.facing, blocked=True
                    )
                    self.hitstop_timer = 0.03
                else:
                    pts = move_data["points"]
                    attacker.score = min(POINTS_TO_WIN, attacker.score + pts)
                    is_heavy = pts >= 1.0
                    if attacker is self.p1:
                        strike_pts = (250 if is_heavy else 100) * (self.tour_cycle if self.is_tour_mode else 1)
                        self._add_run_points(strike_pts)
                    self.sound.play("hit_heavy" if is_heavy else "hit_light")
                    self.renderer.spawn_hit_sparks(
                        contact_x, contact_y, attacker.facing, blocked=False
                    )
                    self.renderer.trigger_shake(
                        duration=0.16 if is_heavy else 0.09,
                        intensity=8.0 if is_heavy else 4.0,
                    )
                    self.hitstop_timer = 0.055 if is_heavy else 0.035

                    if self.is_practice_mode and self.practice is not None:
                        if attacker is self.p1:
                            self.practice.record_player_action(move_key, attacker.state, True)
                    elif attacker.score >= POINTS_TO_WIN:
                        self._handle_match_winner(attacker is self.p1)
                    elif is_heavy:
                        self.state = "POINT_PAUSE"
                        self.pause_timer = 1.15
                        self.renderer.set_referee_call("FULL_POINT", "FULL POINT!", 1.15)
                        self.renderer.show_banner(
                            "FULL POINT!", move_data["name"].upper(), 1.15
                        )
                        self.sound.play("point")
                    else:
                        self.renderer.set_referee_call("HALF_POINT", "HALF POINT!", 1.0)

    def step(self, dt: float) -> None:
        self.elapsed += dt
        self.renderer.update_effects(dt)

        if self.show_help:
            return

        if self.state == "MENU":
            self.p1.anim_time += dt
            self.p2.anim_time += dt
            return

        if self.state == "BONUS":
            self.p1.anim_time += dt
            keys = pygame.key.get_pressed()
            c1 = self._read_p1_controls(keys)
            events = self.bonus.update(dt, self.p1, c1)
            for ev_type, bx, by in events:
                if ev_type == "DEFLECTED":
                    self._add_run_points(150 * (self.tour_cycle if self.is_tour_mode else 1))
                    self.sound.play("block", 0.85)
                    self.renderer.spawn_hit_sparks(bx, by, self.p1.facing, blocked=True)
                elif ev_type == "HIT":
                    self.sound.play("hit_light", 0.75)
                    self.renderer.trigger_shake(0.12, 5.0)
            if self.bonus.timer <= 0:
                if self.is_tour_mode:
                    self._configure_tour_stage(self.tour_step)
                else:
                    self.state = "VICTORY"
                    self.renderer.show_banner(
                        f"BONUS COMPLETE: {self.bonus.deflected_count} DEFLECTED! ({self.run_points} PTS)",
                        f"BEST: {self.scores.best_points} PTS | ENTER: AGAIN | ESC: MENU",
                        3.5,
                    )
                    self.sound.play("point")
            return

        if self.state == "POINT_PAUSE":
            self.pause_timer -= dt
            self.p1.update(dt, self.p2)
            self.p2.update(dt, self.p1)
            if self.pause_timer <= 0:
                if self.pending_bonus_after_pause:
                    self.start_bonus_round(from_tour=True)
                elif self.is_tour_mode and self.p1.score >= POINTS_TO_WIN:
                    self._configure_tour_stage(self.tour_step)
                else:
                    self.p1.reset_position()
                    self.p2.reset_position()
                    self.state = "FIGHT"
                    self.renderer.show_banner("READY - FIGHT!", "", 0.85)
                    self.sound.play("gong")
            return

        if self.state == "VICTORY":
            self.pause_timer -= dt
            self.p1.update(dt, self.p2)
            self.p2.update(dt, self.p1)
            return

        if self.hitstop_timer > 0:
            self.hitstop_timer -= dt
            return

        if self.is_practice_mode:
            self.round_timer = ROUND_TIME_SECONDS
        else:
            self.round_timer -= dt
        if self.round_timer <= 0:
            self.round_timer = 0.0
            if self.p1.score != self.p2.score:
                self._handle_match_winner(self.p1.score > self.p2.score)
            else:
                self.state = "VICTORY"
                self.renderer.show_banner(
                    "TIME UP - DRAW MATCH", "PRESS ENTER FOR REMATCH", 3.5
                )
                self.sound.play("gong")
            return

        keys = pygame.key.get_pressed()
        c1 = self._read_p1_controls(keys)
        if self.is_practice_mode:
            c2 = {"left": False, "right": False, "up": False, "down": False, "punch": False, "kick": False}
        else:
            c2 = self.p2.think_ai(dt, self.p1) if self.p2.is_ai else self._read_p2_controls(keys)

        was_p1_air = not self.p1.on_ground
        was_p2_air = not self.p2.on_ground

        ev1 = self.p1.process_input(c1, self.p2, dt)
        ev2 = self.p2.process_input(c2, self.p1, dt)
        if ev1:
            self.sound.play(ev1, 0.55)
        if ev2:
            self.sound.play(ev2, 0.55)

        self.p1.update(dt, self.p2)
        self.p2.update(dt, self.p1)

        if was_p1_air and self.p1.on_ground:
            self.renderer.spawn_dust(self.p1.x, self.p1.y)
        if was_p2_air and self.p2.on_ground:
            self.renderer.spawn_dust(self.p2.x, self.p2.y)

        if self.is_practice_mode and self.practice is not None:
            if self.p1.state == "FLIP":
                self.practice.record_player_action(None, "FLIP", False)
            self.practice.update(dt, self.p1, self.p2)
        self.resolve_combat()

    def handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type in (pygame.JOYDEVICEADDED, pygame.JOYDEVICEREMOVED):
                self.gamepads.refresh()
            elif event.type == pygame.JOYBUTTONDOWN and self.state == "MENU":
                if event.button in (0, 7):
                    self.start_match(self.menu_index)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_m:
                    self.sound.cycle_mode()
                elif event.key == pygame.K_r:
                    self.cycle_resolution()
                elif event.key == pygame.K_b:
                    self.renderer.cycle_stage()
                    self.sound.play("menu")
                elif event.key == pygame.K_F1 and self.state != "MENU":
                    self.show_help = not self.show_help
                elif event.key == pygame.K_F2 and self.state != "MENU":
                    self.show_hitboxes = not self.show_hitboxes
                elif self.state == "MENU":
                    if event.key == pygame.K_c:
                        self.cycle_p1_outfit()
                    elif event.key == pygame.K_g:
                        self.cycle_p1_character()
                    elif event.key in (pygame.K_UP, pygame.K_w):
                        self.menu_index = (self.menu_index - 1) % len(self.menu_options)
                        self.sound.play("menu")
                    elif event.key in (pygame.K_DOWN, pygame.K_s):
                        self.menu_index = (self.menu_index + 1) % len(self.menu_options)
                        self.sound.play("menu")
                    elif event.key in (pygame.K_LEFT, pygame.K_a):
                        self.renderer.set_stage(self.renderer.stage_index - 1)
                        self.sound.play("menu")
                    elif event.key in (pygame.K_RIGHT, pygame.K_d):
                        self.renderer.cycle_stage()
                        self.sound.play("menu")
                    elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        self.start_match(self.menu_index)
                    elif event.key == pygame.K_ESCAPE:
                        self.running = False
                else:
                    if event.key == pygame.K_ESCAPE:
                        self.state = "MENU"
                        self.show_help = False
                        self.sound.stop_music()
                    elif event.key == pygame.K_RETURN and self.state == "VICTORY":
                        self.start_match(self.menu_index)
                    elif self.is_practice_mode and self.practice is not None:
                        if event.key == pygame.K_t:
                            self.practice.toggle_tutorial()
                            self.sound.play("menu")
                        elif event.key == pygame.K_n:
                            self.practice.next_drill()
                            self.sound.play("menu")

    def run(self) -> None:
        while self.running:
            dt = min(0.05, self.clock.tick(FPS) / 1000.0)
            self.handle_events()
            self.step(dt)

            res = WINDOW_RESOLUTIONS[self.res_index]
            res_label = f"{res[0]}x{res[1]}"
            outfit_name = FIGHTER_OUTFITS[self.outfit_index]["name"]
            if self.state == "MENU":
                best_summary = (
                    f"RECORD: {self.scores.best_points} PTS  |  "
                    f"MAX CYCLE: {self.scores.best_cycle} ({self.scores.best_belt})"
                )
                self.renderer.render_menu(
                    self.screen,
                    self.p1,
                    self.p2,
                    self.elapsed,
                    self.menu_options,
                    self.menu_index,
                    res_label,
                    self.sound.mode_label,
                    outfit_name=outfit_name,
                    pad_label=self.gamepads.status_label,
                    fighter_label=PLAYER_CHARACTERS[self.char_index]["label"],
                    best_summary=best_summary,
                )
            elif self.state == "BONUS":
                self.renderer.render_bonus(
                    self.screen,
                    self.p1,
                    self.bonus,
                    self.elapsed,
                    self.sound.mode_label,
                )
            else:
                self.renderer.render_fight(
                    self.screen,
                    self.p1,
                    self.p2,
                    self.round_timer,
                    self.elapsed,
                    self.mode_label,
                    self.sound.mode_label,
                    belt_name=self.p1_belt_name,
                    run_points=self.run_points,
                    best_points=self.scores.best_points,
                    show_help=self.show_help,
                    show_hitboxes=self.show_hitboxes,
                    practice_session=self.practice if self.is_practice_mode else None,
                )
            pygame.display.flip()

        pygame.quit()
        sys.exit(0)


if __name__ == "__main__":
    KungFuMontenegroGame().run()
