"""
Interactive Practice & Tutorial session controller for KungFu Montenegro (v0.9.10).
Guides players through moves, combinations, flips, and dummy resets without
round point limits, with a wide, text-wrapped HUD panel that never overflows.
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
        instruction="Step close to the training dummy and land a fast jab.",
        keys_hint="Left/Right + SPACE",
        target_move="JAB",
    ),
    TutorialDrill(
        drill_id="LOW_PUNCH",
        title="2. LOW LUNGE PUNCH (0.5 PT)",
        instruction="Crouch low and strike under a standing guard.",
        keys_hint="Hold DOWN + SPACE",
        target_move="LOW_PUNCH",
    ),
    TutorialDrill(
        drill_id="DIAG_PUNCH",
        title="3. RISING DIAGONAL PUNCH (1.0 PT)",
        instruction="Execute an upward diagonal knockdown strike.",
        keys_hint="UP + Forward + SPACE",
        target_move="DIAG_PUNCH",
    ),
    TutorialDrill(
        drill_id="SIDE_KICK",
        title="4. SIDE KICK (1.0 PT)",
        instruction="Snap a mid-range side kick from neutral stance.",
        keys_hint="X",
        target_move="SIDE_KICK",
    ),
    TutorialDrill(
        drill_id="SWEEP",
        title="5. LOW FOOT SWEEP (1.0 PT)",
        instruction="Sweep the dummy off its feet with a low kick.",
        keys_hint="Hold DOWN + X",
        target_move="SWEEP",
    ),
    TutorialDrill(
        drill_id="BACK_KICK",
        title="6. REVERSE BACK KICK (1.0 PT)",
        instruction="Kick backward to hit an opponent behind you.",
        keys_hint="Hold Back + X",
        target_move="BACK_KICK",
    ),
    TutorialDrill(
        drill_id="HIGH_KICK",
        title="7. ROUNDHOUSE HEAD KICK (1.0 PT)",
        instruction="Deliver a high knockdown roundhouse kick.",
        keys_hint="Hold Forward + X",
        target_move="HIGH_KICK",
    ),
    TutorialDrill(
        drill_id="FLIP",
        title="8. ACROBATIC FLIP",
        instruction="Vault through the air to switch sides or retreat.",
        keys_hint="UP + Left/Right",
        target_state="FLIP",
    ),
]


def _wrap_text(text: str, font: pygame.font.Font, max_width: int) -> list[str]:
    words = text.split()
    if not words:
        return [""]
    lines: list[str] = []
    current = words[0]
    for word in words[1:]:
        candidate = f"{current} {word}"
        if font.size(candidate)[0] <= max_width:
            current = candidate
        else:
            lines.append(current)
            current = word
    lines.append(current)
    return lines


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
        dummy.score = 0.0
        p1.score = 0.0
        if dummy.x < ARENA_LEFT + 60:
            dummy.x = ARENA_LEFT + 60
        elif dummy.x > ARENA_RIGHT - 60:
            dummy.x = ARENA_RIGHT - 60
        if dummy.y > FLOOR_Y:
            dummy.y = FLOOR_Y

    def render_overlay(
        self,
        target: pygame.Surface,
        font: pygame.font.Font,
        font_small: pygame.font.Font,
    ) -> None:
        box_w = 880
        pad_x = 18
        inner_w = box_w - pad_x * 2
        bx = (BASE_WIDTH - box_w) // 2
        by = 86

        if self.tutorial_enabled:
            drill = self.current_drill
            instr_lines = _wrap_text(drill.instruction, font_small, inner_w)
            box_h = 92 + len(instr_lines) * 22
        else:
            instr_lines = []
            box_h = 66

        panel = pygame.Surface((box_w, box_h), pygame.SRCALPHA)
        panel.fill((12, 12, 24, 222))
        pygame.draw.rect(panel, PALETTE["hud_border"], (0, 0, box_w, box_h), 2, border_radius=8)

        mode_str = (
            f"PRACTICE ({len(self.completed_ids)}/{len(TUTORIAL_DRILLS)} DRILLS)  |  "
            "[T] TUTORIAL/FREE  |  [N] NEXT DRILL"
        )
        panel.blit(font_small.render(mode_str, True, PALETTE["text_gold"]), (pad_x, 8))

        if self.tutorial_enabled:
            drill = self.current_drill
            done_mark = " [DONE]" if drill.drill_id in self.completed_ids else ""
            panel.blit(
                font.render(f"{drill.title}{done_mark}", True, PALETTE["text_light"]),
                (pad_x, 30),
            )
            cur_y = 60
            for line in instr_lines:
                panel.blit(font_small.render(line, True, PALETTE["text_dim"]), (pad_x, cur_y))
                cur_y += 22
            panel.blit(
                font_small.render(f"KEYS: {drill.keys_hint}", True, (125, 225, 255)),
                (pad_x, cur_y + 2),
            )
        else:
            panel.blit(
                font_small.render(
                    f"Free Sparring Dummy  |  Hits Landed: {self.hits_landed}",
                    True,
                    PALETTE["text_light"],
                ),
                (pad_x, 36),
            )

        target.blit(panel, (bx, by))

        if self.banner_timer > 0.0 and self.banner_text:
            lbl = font_small.render(self.banner_text, True, (20, 18, 26))
            pw = min(box_w, lbl.get_width() + 28)
            px = (BASE_WIDTH - pw) // 2
            py = by + box_h + 8
            pygame.draw.rect(target, (255, 224, 102), (px, py, pw, 28), border_radius=6)
            target.blit(lbl, (px + (pw - lbl.get_width()) // 2, py + 5))
