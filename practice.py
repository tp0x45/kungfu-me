"""
Interactive Practice & Tutorial session controller for KungFu Montenegro (v0.9.9).
Guides players through moves, combinations, flips, and dummy resets without
round point limits.
"""

from __future__ import annotations

from dataclasses import dataclass
import pygame

from config import ARENA_LEFT, ARENA_RIGHT, BASE_WIDTH, FLOOR_Y, PALETTE


@dataclass(frozen=True)
class TutorialDrill:
    drill_id: str
    title: str
    instruction: str
    keys_hint: str
    target_move: str | None = None
    target_state: str | None = None


TUTORIAL_DRILLS: list[TutorialDrill] = [
    TutorialDrill(
        drill_id="JAB",
        title="1. QUICK JAB (0.5 PT)",
        instruction="Step close to the training dummy and press SPACE to land a fast jab.",
        keys_hint="Move Left/Right + SPACE",
        target_move="JAB",
    ),
    TutorialDrill(
        drill_id="LOW_PUNCH",
        title="2. LOW LUNGE PUNCH (0.5 PT)",
        instruction="Hold DOWN while pressing SPACE to strike low.",
        keys_hint="DOWN + SPACE",
        target_move="LOW_PUNCH",
    ),
    TutorialDrill(
        drill_id="DIAG_PUNCH",
        title="3. RISING DIAGONAL PUNCH (1.0 PT)",
        instruction="Combine UP + forward direction with SPACE for a rising strike.",
        keys_hint="UP + Forward + SPACE",
        target_move="DIAG_PUNCH",
    ),
    TutorialDrill(
        drill_id="SIDE_KICK",
        title="4. SIDE KICK (1.0 PT)",
        instruction="Press X in stance to snap out a mid-range side kick.",
        keys_hint="X",
        target_move="SIDE_KICK",
    ),
    TutorialDrill(
        drill_id="SWEEP",
        title="5. LOW FOOT SWEEP (1.0 PT)",
        instruction="Hold DOWN and press X to sweep low.",
        keys_hint="DOWN + X",
        target_move="SWEEP",
    ),
    TutorialDrill(
        drill_id="BACK_KICK",
        title="6. REVERSE BACK KICK (1.0 PT)",
        instruction="Hold away from opponent and press X for a reverse kick.",
        keys_hint="Back + X",
        target_move="BACK_KICK",
    ),
    TutorialDrill(
        drill_id="HIGH_KICK",
        title="7. ROUNDHOUSE HEAD KICK (1.0 PT)",
        instruction="Land a high roundhouse kick on the dummy.",
        keys_hint="Forward + X",
        target_move="HIGH_KICK",
    ),
    TutorialDrill(
        drill_id="FLIP",
        title="8. ACROBATIC FLIP",
        instruction="Press UP + directional movement to execute an aerial flip.",
        keys_hint="UP + Left/Right",
        target_state="FLIP",
    ),
]


class PracticeSession:
    """Tracks interactive tutorial progress and keeps the practice dummy ready."""

    def __init__(self, tutorial_enabled: bool = True) -> None:
        self.tutorial_enabled = tutorial_enabled
        self.drill_idx = 0
        self.completed_ids: set[str] = set()
        self.hits_landed = 0
        self.banner_timer = 0.0
        self.banner_text = ""

    @property
    def current_drill(self) -> TutorialDrill:
        return TUTORIAL_DRILLS[self.drill_idx % len(TUTORIAL_DRILLS)]

    def toggle_tutorial(self) -> None:
        self.tutorial_enabled = not self.tutorial_enabled
        self.banner_text = "TUTORIAL ON" if self.tutorial_enabled else "FREE PRACTICE"
        self.banner_timer = 1.4

    def next_drill(self) -> None:
        self.drill_idx = (self.drill_idx + 1) % len(TUTORIAL_DRILLS)

    def prev_drill(self) -> None:
        self.drill_idx = (self.drill_idx - 1) % len(TUTORIAL_DRILLS)

    def record_player_action(self, move_key: str | None, state: str, landed_hit: bool) -> None:
        if landed_hit:
            self.hits_landed += 1
        if not self.tutorial_enabled:
            return
        drill = self.current_drill
        matched = False
        if drill.target_move and move_key == drill.target_move and landed_hit:
            matched = True
        elif drill.target_state and state == drill.target_state:
            matched = True
        if matched:
            self.completed_ids.add(drill.drill_id)
            self.banner_text = f"COMPLETED: {drill.title}"
            self.banner_timer = 1.6
            self.next_drill()

    def update(self, dt: float, p1, dummy) -> None:
        if self.banner_timer > 0.0:
            self.banner_timer = max(0.0, self.banner_timer - dt)
        # Keep dummy healthy and inside arena bounds so practice never ends unexpectedly
        dummy.points = 0.0
        p1.points = 0.0
        if dummy.x < ARENA_LEFT + 60:
            dummy.x = ARENA_LEFT + 60
        elif dummy.x > ARENA_RIGHT - 60:
            dummy.x = ARENA_RIGHT - 60
        if dummy.y > FLOOR_Y:
            dummy.y = FLOOR_Y

    def render_overlay(self, target: pygame.Surface, font: pygame.font.Font, font_small: pygame.font.Font) -> None:
        box_w = 560
        box_h = 104 if self.tutorial_enabled else 62
        bx = (BASE_WIDTH - box_w) // 2
        by = 92
        pygame.draw.rect(target, PALETTE["hud_bg"], (bx, by, box_w, box_h), border_radius=8)
        pygame.draw.rect(target, PALETTE["hud_border"], (bx, by, box_w, box_h), 2, border_radius=8)

        mode_str = f"PRACTICE ({len(self.completed_ids)}/{len(TUTORIAL_DRILLS)} DRILLS)  [T] TOGGLE  [N] NEXT"
        target.blit(font_small.render(mode_str, True, PALETTE["text_gold"]), (bx + 14, by + 8))

        if self.tutorial_enabled:
            drill = self.current_drill
            done_mark = " [DONE]" if drill.drill_id in self.completed_ids else ""
            target.blit(font.render(f"{drill.title}{done_mark}", True, PALETTE["text_light"]), (bx + 14, by + 30))
            target.blit(font_small.render(f"{drill.instruction}  ->  {drill.keys_hint}", True, PALETTE["text_dim"]), (bx + 14, by + 64))
        else:
            target.blit(font_small.render(f"Free Sparring Dummy  |  Hits Landed: {self.hits_landed}", True, PALETTE["text_light"]), (bx + 14, by + 32))

        if self.banner_timer > 0.0 and self.banner_text:
            lbl = font_small.render(self.banner_text, True, (20, 18, 26))
            pw = lbl.get_width() + 24
            px = (BASE_WIDTH - pw) // 2
            py = by + box_h + 8
            pygame.draw.rect(target, (255, 224, 102), (px, py, pw, 28), border_radius=6)
            target.blit(lbl, (px + 12, py + 5))
