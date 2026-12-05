"""
16-bit Neo-Geo sprite sheet slicer + palette recolorer + aspect-safe pose
alignment for KungFu Montenegro v0.9.1.

- Preserves natural aspect ratios across standing, low crouch/sweep, and high
  diagonal kick poses so limbs never stretch or clip.
- Gives Player 2 (and AI rivals) warm auburn-brown hair & beard tones
  (Chuck Norris style) paired with a white gi & red belt.
"""

from __future__ import annotations

from collections import deque
import math
import os
import pygame

from config import FLOOR_Y, PALETTE, resource_path
from fighter import Fighter

POSE_STANCE = 0
POSE_PUNCH = 1
POSE_DIAG_PUNCH = 2
POSE_HIGH_KICK = 3
POSE_SWEEP = 4
POSE_BLOCK = 5


class _NeoGeoSpriteBank:
    """Loads, segments, aspect-fits, and recolors a 6-pose sprite sheet."""

    def __init__(self) -> None:
        self.poses: list[pygame.Surface] = []
        self._recolor_cache: dict[
            tuple[int, tuple[int, int, int], tuple[int, int, int], bool],
            pygame.Surface,
        ] = {}
        self._loaded = False
        self._load_sheet()

    def _find_sheet_path(self) -> str | None:
        candidates = [
            "assets/sprite/fighter_p1",
            "assets/sprites/fighter_p1",
            "assets/sprite/p1",
            "assets/sprites/p1",
            "assets/sprite/fighter",
        ]
        for stem in candidates:
            for ext in (".png", ".jpg", ".jpeg", ".webp"):
                p = resource_path(stem + ext)
                if os.path.isfile(p):
                    return p
        for folder in ("assets/sprite", "assets/sprites"):
            dpath = resource_path(folder)
            if os.path.isdir(dpath):
                for fn in sorted(os.listdir(dpath)):
                    low = fn.lower()
                    if low.endswith((".png", ".jpg", ".jpeg", ".webp")):
                        return os.path.join(dpath, fn)
        return None

    def _load_sheet(self) -> None:
        path = self._find_sheet_path()
        if not path:
            return
        try:
            raw = pygame.image.load(path)
        except pygame.error:
            return

        w, h = raw.get_size()
        if w < 60 or h < 40:
            return

        rgba = pygame.Surface((w, h), pygame.SRCALPHA)
        rgba.blit(raw, (0, 0))
        self._flood_remove_white_bg(rgba)

        non_empty_cols = [
            x for x in range(w) if any(rgba.get_at((x, y)).a > 24 for y in range(h))
        ]
        if not non_empty_cols:
            return

        spans: list[tuple[int, int]] = []
        start = non_empty_cols[0]
        prev = non_empty_cols[0]
        for x in non_empty_cols[1:]:
            if x - prev > 12:
                spans.append((start, prev + 1))
                start = x
            prev = x
        spans.append((start, prev + 1))

        if len(spans) < 6:
            seg_w = w / 6.0
            spans = [(int(i * seg_w), int((i + 1) * seg_w)) for i in range(6)]
        elif len(spans) > 6:
            spans = spans[:6]

        # Measure upright stance height as reference scale so low/high poses
        # preserve exact proportions without vertical stretching or clipping.
        cropped_list: list[pygame.Surface] = []
        for x0, x1 in spans:
            sub = rgba.subsurface(pygame.Rect(x0, 0, max(1, x1 - x0), h)).copy()
            bbox = sub.get_bounding_rect(min_alpha=24)
            cropped = sub.subsurface(bbox).copy() if (bbox.width > 4 and bbox.height > 4) else sub
            cropped_list.append(cropped)

        ref_h = float(max(1, cropped_list[0].get_height()))
        px_per_unit = 188.0 / ref_h

        for idx, cropped in enumerate(cropped_list):
            cw, ch = cropped.get_size()
            new_w = max(24, int(round(cw * px_per_unit)))
            new_h = max(32, int(round(ch * px_per_unit)))
            # Cap height cleanly so high kicks/punches never exceed 228px
            if new_h > 228:
                cap = 228.0 / float(new_h)
                new_h = 228
                new_w = max(24, int(round(new_w * cap)))
            self.poses.append(pygame.transform.smoothscale(cropped, (new_w, new_h)))

        self._loaded = len(self.poses) >= 2

    @staticmethod
    def _flood_remove_white_bg(surf: pygame.Surface) -> None:
        w, h = surf.get_size()
        visited = bytearray(w * h)
        q: deque[tuple[int, int]] = deque()

        def is_bg(px: pygame.Color) -> bool:
            return px.r >= 232 and px.g >= 232 and px.b >= 232

        for x in range(w):
            for y in (0, h - 1):
                if is_bg(surf.get_at((x, y))):
                    idx = y * w + x
                    if not visited[idx]:
                        visited[idx] = 1
                        surf.set_at((x, y), (255, 255, 255, 0))
                        q.append((x, y))
        for y in range(h):
            for x in (0, w - 1):
                if is_bg(surf.get_at((x, y))):
                    idx = y * w + x
                    if not visited[idx]:
                        visited[idx] = 1
                        surf.set_at((x, y), (255, 255, 255, 0))
                        q.append((x, y))

        while q:
            cx, cy = q.popleft()
            for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
                if 0 <= nx < w and 0 <= ny < h:
                    nidx = ny * w + nx
                    if not visited[nidx]:
                        visited[nidx] = 1
                        if is_bg(surf.get_at((nx, ny))):
                            surf.set_at((nx, ny), (255, 255, 255, 0))
                            q.append((nx, ny))

    def get_pose(
        self,
        pose_idx: int,
        suit_col: tuple[int, int, int],
        shade_col: tuple[int, int, int],
        auburn_hair: bool = False,
    ) -> pygame.Surface | None:
        if not self._loaded:
            return None
        idx = min(pose_idx, len(self.poses) - 1)
        key = (idx, suit_col, shade_col, auburn_hair)
        if key in self._recolor_cache:
            return self._recolor_cache[key]

        base = self.poses[idx].copy()
        is_default_yellow = suit_col[0] > 215 and suit_col[1] > 175 and suit_col[2] < 60
        if is_default_yellow and not auburn_hair:
            self._recolor_cache[key] = base
            return base

        w, h = base.get_size()
        for y in range(h):
            for x in range(w):
                px = base.get_at((x, y))
                if px.a < 24:
                    continue

                # Recolor yellow suit pixels when non-yellow outfit is chosen
                if not is_default_yellow and px.r > 155 and px.g > 115 and px.b < 95:
                    lum = min(1.25, max(0.45, px.g / 205.0))
                    if lum < 0.78:
                        nr = min(255, int(shade_col[0] * (lum / 0.75)))
                        ng = min(255, int(shade_col[1] * (lum / 0.75)))
                        nb = min(255, int(shade_col[2] * (lum / 0.75)))
                    else:
                        nr = min(255, int(suit_col[0] * lum))
                        ng = min(255, int(suit_col[1] * lum))
                        nb = min(255, int(suit_col[2] * lum))
                    base.set_at((x, y), (nr, ng, nb, px.a))

                # Recolor dark hair & beard/jawline pixels into Chuck Norris auburn-brown
                elif auburn_hair and px.r < 68 and px.g < 64 and px.b < 72:
                    # Head zone: top ~28% of sprite (hair) or jaw/chin region (beard)
                    in_head_band = y < int(h * 0.30)
                    in_beard_band = int(h * 0.14) <= y <= int(h * 0.27)
                    if in_head_band or in_beard_band:
                        bright = max(0.55, (px.r + px.g + px.b) / 90.0)
                        nr = min(255, int(146 * bright))
                        ng = min(255, int(68 * bright))
                        nb = min(255, int(30 * bright))
                        base.set_at((x, y), (nr, ng, nb, px.a))

        self._recolor_cache[key] = base
        return base


_BANK: _NeoGeoSpriteBank | None = None


def _get_bank() -> _NeoGeoSpriteBank:
    global _BANK
    if _BANK is None:
        _BANK = _NeoGeoSpriteBank()
    return _BANK


def _select_pose_index(f: Fighter) -> int:
    if f.state == "BLOCK":
        return POSE_BLOCK
    if f.state == "ATTACK" and f.current_move:
        mv = f.current_move
        if mv == "DIAG_PUNCH":
            return POSE_DIAG_PUNCH
        if mv in ("JAB", "PALM", "LOW_PUNCH"):
            return POSE_PUNCH
        if mv in ("SIDE_KICK", "HIGH_KICK", "BACK_KICK", "JUMP_KICK"):
            return POSE_HIGH_KICK
        if mv == "SWEEP":
            return POSE_SWEEP
    if f.is_crouching:
        return POSE_SWEEP
    return POSE_STANCE


def render_referee_hd(
    target: pygame.Surface,
    x: int,
    y: int,
    gaze_dir: int,
    call_state: str,
    callout_text: str,
    elapsed: float,
    font_small: pygame.font.Font,
) -> None:
    outline = PALETTE["outline"]
    vest = PALETTE["ref_vest"]
    gold = PALETTE["ref_gold"]
    shirt = PALETTE["ref_shirt"]
    trousers = PALETTE["ref_trousers"]
    skin = PALETTE["skin"]
    skin_sh = PALETTE["skin_shade"]

    bob = int(math.sin(elapsed * 4.5) * 1.5)
    hip_y = y - 66 + bob
    sh_y = y - 116 + bob
    head_y = y - 134 + bob

    sh_surf = pygame.Surface((64, 12), pygame.SRCALPHA)
    pygame.draw.ellipse(sh_surf, (10, 10, 16, 145), (0, 0, 64, 12))
    target.blit(sh_surf, (x - 32, y - 5))

    for sx, ex in ((-8, -12), (8, 12)):
        pts = [(sx - 8, hip_y), (sx + 8, hip_y), (ex + 6, y - 4), (ex - 6, y - 4)]
        pygame.draw.polygon(target, outline, [(x + px - 2, py) for px, py in pts])
        pygame.draw.polygon(target, outline, [(x + px + 2, py) for px, py in pts])
        pygame.draw.polygon(target, trousers, [(x + px, py) for px, py in pts])
        pygame.draw.rect(target, (26, 28, 36), (x + ex - 7, y - 7, 15, 5))

    torso = [(x - 17, sh_y), (x + 17, sh_y), (x + 14, hip_y + 4), (x - 14, hip_y + 4)]
    pygame.draw.polygon(target, outline, [(px - 2, py - 2) for px, py in torso])
    pygame.draw.polygon(target, outline, [(px + 2, py + 2) for px, py in torso])
    pygame.draw.polygon(target, vest, torso)
    pygame.draw.polygon(target, shirt, [(x - 6, sh_y), (x + 6, sh_y), (x, sh_y + 24)])
    pygame.draw.line(target, gold, (x - 7, sh_y + 1), (x - 2, hip_y - 4), 2)
    pygame.draw.line(target, gold, (x + 7, sh_y + 1), (x + 2, hip_y - 4), 2)
    pygame.draw.rect(target, gold, (x - 14, hip_y - 4, 28, 7))

    hx = x + gaze_dir * 2
    pygame.draw.circle(target, outline, (hx, head_y), 12)
    pygame.draw.circle(target, skin_sh, (hx, head_y), 10)
    pygame.draw.circle(target, skin, (hx + gaze_dir, head_y - 1), 9)
    pygame.draw.line(target, (48, 36, 32), (hx - 5, head_y + 3), (hx + 5, head_y + 3), 2)
    pygame.draw.rect(target, outline, (hx + gaze_dir * 4 - 2, head_y - 3, 3, 2))
    pygame.draw.rect(target, (20, 20, 24), (hx - 11, head_y - 14, 22, 5))
    pygame.draw.rect(target, vest, (hx - 10, head_y - 18, 20, 5))
    pygame.draw.line(target, gold, (hx - 10, head_y - 14), (hx + 10, head_y - 14), 1)

    left_hand = (x - 18, hip_y - 6)
    right_hand = (x + 18, hip_y - 6)
    if call_state == "HALF_POINT":
        if gaze_dir >= 0:
            right_hand = (x + 36, sh_y - 14)
        else:
            left_hand = (x - 36, sh_y - 14)
    elif call_state in ("FULL_POINT", "WINNER"):
        if gaze_dir >= 0:
            right_hand = (x + 20, sh_y - 42)
        else:
            left_hand = (x - 20, sh_y - 42)

    pygame.draw.line(target, outline, (x - 14, sh_y + 4), left_hand, 11)
    pygame.draw.line(target, shirt, (x - 14, sh_y + 4), left_hand, 7)
    pygame.draw.line(target, outline, (x + 14, sh_y + 4), right_hand, 11)
    pygame.draw.line(target, shirt, (x + 14, sh_y + 4), right_hand, 7)

    if callout_text:
        lbl = font_small.render(callout_text, True, (20, 18, 26))
        bw = lbl.get_width() + 20
        bh = 28
        bx = x - bw // 2
        by = head_y - 54
        pygame.draw.rect(target, (255, 248, 224), (bx, by, bw, bh), border_radius=6)
        pygame.draw.rect(target, outline, (bx, by, bw, bh), 2, border_radius=6)
        target.blit(lbl, (bx + 10, by + 4))


def render_fighter_hd(
    target: pygame.Surface, f: Fighter, is_reflection: bool = False
) -> None:
    bank = _get_bank()
    pose_idx = _select_pose_index(f)
    # Give P2 / AI fighters distinct Chuck Norris auburn-brown hair & beard
    use_auburn = bool(f.is_ai or "P2" in f.name.upper())
    pose_surf = bank.get_pose(pose_idx, f.suit_color, f.shade_color, auburn_hair=use_auburn)

    if pose_surf is not None:
        flipped = pygame.transform.flip(pose_surf, f.facing == -1, False)
        if f.state == "KNOCKDOWN":
            flipped = pygame.transform.rotate(flipped, 82.0 * f.facing)
        elif f.state == "FLIP" and abs(f.flip_angle) > 1.0:
            flipped = pygame.transform.rotate(flipped, f.flip_angle)

        x = int(f.x)
        y = int(f.y)
        if is_reflection:
            refl = pygame.transform.flip(flipped, False, True)
            refl.set_alpha(46)
            rect = refl.get_rect(midtop=(x, FLOOR_Y - 2))
            target.blit(refl, rect.topleft)
            return

        if f.state == "FLIP" and abs(f.flip_angle) > 1.0:
            rect = flipped.get_rect(center=(x, y - 92))
        else:
            rect = flipped.get_rect(midbottom=(x, y + 2))
        target.blit(flipped, rect.topleft)
        return

    _render_fallback_fighter(target, f, is_reflection)


def _render_fallback_fighter(
    target: pygame.Surface, f: Fighter, is_reflection: bool
) -> None:
    box_w, box_h = 280, 230
    canvas = pygame.Surface((box_w, box_h), pygame.SRCALPHA)
    cx = box_w // 2
    foot_y = box_h - 14
    d = f.facing
    suit = f.suit_color
    shade = f.shade_color
    belt = f.belt_color
    skin = PALETTE["skin"]
    hair = PALETTE["hair"]
    outline = PALETTE["outline"]

    crouch = 46 if f.is_crouching else 0
    hip = (cx, foot_y - 82 + crouch)
    shoulder = (cx + d * 4, foot_y - 140 + crouch)
    head = (cx + d * 6, foot_y - 162 + crouch)

    for leg_dx in (-14, 14):
        pts = [
            (hip[0] + leg_dx - 10, hip[1]),
            (hip[0] + leg_dx + 10, hip[1]),
            (cx + leg_dx + 8, foot_y - 6),
            (cx + leg_dx - 8, foot_y - 6),
        ]
        pygame.draw.polygon(canvas, outline, [(px - 2, py) for px, py in pts])
        pygame.draw.polygon(canvas, outline, [(px + 2, py) for px, py in pts])
        pygame.draw.polygon(canvas, suit, pts)
        pygame.draw.rect(canvas, (30, 32, 42), (int(cx + leg_dx - 8), foot_y - 8, 18, 8))

    torso = [
        (shoulder[0] - d * 18, shoulder[1]),
        (shoulder[0] + d * 20, shoulder[1]),
        (hip[0] + d * 15, hip[1] + 6),
        (hip[0] - d * 15, hip[1] + 6),
    ]
    pygame.draw.polygon(canvas, outline, [(px - 2, py - 2) for px, py in torso])
    pygame.draw.polygon(canvas, outline, [(px + 2, py + 2) for px, py in torso])
    pygame.draw.polygon(canvas, suit, torso)
    pygame.draw.polygon(
        canvas,
        shade,
        [
            (shoulder[0] - d * 17, shoulder[1]),
            (shoulder[0] - d * 3, shoulder[1]),
            (hip[0] - d * 3, hip[1] + 4),
            (hip[0] - d * 14, hip[1] + 4),
        ],
    )
    pygame.draw.rect(canvas, belt, (int(hip[0] - 16), int(hip[1] - 4), 32, 8))

    hx, hy = int(head[0]), int(head[1])
    pygame.draw.circle(canvas, outline, (hx, hy), 13)
    pygame.draw.circle(canvas, skin, (hx, hy), 11)
    pygame.draw.arc(canvas, hair, (hx - 11, hy - 12, 22, 18), 0, math.pi, 6)

    hand_x = shoulder[0] + d * (86 if f.state == "ATTACK" else 34)
    hand_y = shoulder[1] + (-28 if f.current_move == "DIAG_PUNCH" else 14)
    pygame.draw.line(canvas, outline, shoulder, (hand_x, hand_y), 14)
    pygame.draw.line(canvas, suit, shoulder, (hand_x, hand_y), 10)
    pygame.draw.circle(canvas, skin, (int(hand_x), int(hand_y)), 7)

    x, y = int(f.x), int(f.y)
    if is_reflection:
        refl = pygame.transform.flip(canvas, False, True)
        refl.set_alpha(42)
        target.blit(refl, refl.get_rect(midtop=(x, FLOOR_Y - 10)).topleft)
    else:
        target.blit(canvas, canvas.get_rect(midbottom=(x, y + 14)).topleft)
