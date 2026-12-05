"""
Realistic 16-bit Neo-Geo style articulated martial artist and Montenegrin Referee
renderer (v0.8.0). Uses realistic 1:7 head-to-body athletic proportions (~185px tall),
5-tone cel-shading, pectoral/core shading, tapered deltoid/forearm and thigh/calf
musculature, detailed martial-arts footwear, 3-phase strike kinematics, and
an animated Referee in traditional Montenegrin folk costume.
"""

from __future__ import annotations

import math
import pygame

from config import FLOOR_Y, MOVES, PALETTE
from fighter import Fighter


def _draw_tapered_limb(
    surf: pygame.Surface,
    p1: tuple[float, float],
    p2: tuple[float, float],
    w1: float,
    w2: float,
    main_col: tuple[int, int, int],
    shade_col: tuple[int, int, int],
    hi_col: tuple[int, int, int] | None = None,
    stripe_col: tuple[int, int, int] | None = None,
) -> None:
    x1, y1 = p1
    x2, y2 = p2
    dx = x2 - x1
    dy = y2 - y1
    length = math.hypot(dx, dy)
    r1 = w1 * 0.5
    r2 = w2 * 0.5
    if length < 0.5:
        pygame.draw.circle(surf, PALETTE["outline"], (int(x1), int(y1)), int(r1) + 2)
        pygame.draw.circle(surf, main_col, (int(x1), int(y1)), int(r1))
        return

    nx = -dy / length
    ny = dx / length
    or1 = r1 + 2.0
    or2 = r2 + 2.0

    out_pts = [
        (x1 + nx * or1, y1 + ny * or1),
        (x2 + nx * or2, y2 + ny * or2),
        (x2 - nx * or2, y2 - ny * or2),
        (x1 - nx * or1, y1 - ny * or1),
    ]
    pygame.draw.polygon(surf, PALETTE["outline"], out_pts)
    pygame.draw.circle(surf, PALETTE["outline"], (int(x1), int(y1)), int(or1))
    pygame.draw.circle(surf, PALETTE["outline"], (int(x2), int(y2)), int(or2))

    in_pts = [
        (x1 + nx * r1, y1 + ny * r1),
        (x2 + nx * r2, y2 + ny * r2),
        (x2 - nx * r2, y2 - ny * r2),
        (x1 - nx * r1, y1 - ny * r1),
    ]
    pygame.draw.polygon(surf, main_col, in_pts)
    pygame.draw.circle(surf, main_col, (int(x1), int(y1)), int(r1))
    pygame.draw.circle(surf, main_col, (int(x2), int(y2)), int(r2))

    sh_pts = [
        (x1 - nx * (r1 * 0.26), y1 - ny * (r1 * 0.26)),
        (x2 - nx * (r2 * 0.26), y2 - ny * (r2 * 0.26)),
        (x2 - nx * r2, y2 - ny * r2),
        (x1 - nx * r1, y1 - ny * r1),
    ]
    pygame.draw.polygon(surf, shade_col, sh_pts)

    if hi_col is not None:
        pygame.draw.line(
            surf,
            hi_col,
            (int(x1 + nx * (r1 * 0.56)), int(y1 + ny * (r1 * 0.56))),
            (int(x2 + nx * (r2 * 0.56)), int(y2 + ny * (r2 * 0.56))),
            2,
        )

    if stripe_col is not None:
        pygame.draw.line(
            surf,
            stripe_col,
            (int(x1 + nx * (r1 * 0.16)), int(y1 + ny * (r1 * 0.16))),
            (int(x2 + nx * (r2 * 0.16)), int(y2 + ny * (r2 * 0.16))),
            2,
        )


def _draw_fist(
    surf: pygame.Surface,
    pos: tuple[float, float],
    facing: int,
    radius: int = 7,
) -> None:
    cx, cy = int(pos[0]), int(pos[1])
    pygame.draw.circle(surf, PALETTE["outline"], (cx, cy), radius + 2)
    pygame.draw.circle(surf, PALETTE["skin_shade"], (cx, cy), radius)
    pygame.draw.circle(surf, PALETTE["skin"], (cx + facing, cy - 1), max(2, radius - 2))
    pygame.draw.circle(surf, PALETTE["skin_hi"], (cx + facing * 2, cy - 2), 2)


def _draw_shoe(
    surf: pygame.Surface,
    ankle: tuple[float, float],
    facing: int,
    raised: bool = False,
) -> None:
    ax, ay = int(ankle[0]), int(ankle[1])
    if raised:
        pts = [
            (ax - facing * 6, ay - 6),
            (ax + facing * 13, ay - 4),
            (ax + facing * 15, ay + 4),
            (ax - facing * 6, ay + 5),
        ]
    else:
        pts = [
            (ax - facing * 8, ay - 6),
            (ax + facing * 15, ay - 2),
            (ax + facing * 17, ay + 4),
            (ax - facing * 9, ay + 4),
        ]
    pygame.draw.polygon(surf, PALETTE["outline"], [(px - 2, py - 2) for px, py in pts])
    pygame.draw.polygon(surf, PALETTE["outline"], [(px + 2, py + 2) for px, py in pts])
    pygame.draw.polygon(surf, (30, 32, 42), pts)
    pygame.draw.line(
        surf,
        (225, 228, 236),
        (ax - facing * 7, ay + 3),
        (ax + facing * 15, ay + 3),
        2,
    )


def _draw_sculpted_head(
    surf: pygame.Surface,
    head_pos: tuple[float, float],
    facing: int,
    belt_col: tuple[int, int, int],
) -> None:
    """Realistic 1:7 proportional martial-artist head & neck."""
    hx, hy = int(head_pos[0]), int(head_pos[1])
    outline = PALETTE["outline"]
    skin = PALETTE["skin"]
    skin_sh = PALETTE["skin_shade"]
    hair = PALETTE["hair"]

    # Muscular neck
    pygame.draw.rect(surf, outline, (hx - 7, hy + 8, 14, 12))
    pygame.draw.rect(surf, skin_sh, (hx - 5, hy + 9, 10, 10))

    # Realistic 1:7 cranium + sculpted jawline
    head_pts = [
        (hx - facing * 9, hy - 11),
        (hx + facing * 8, hy - 11),
        (hx + facing * 12, hy - 2),
        (hx + facing * 9, hy + 9),
        (hx + facing * 1, hy + 12),
        (hx - facing * 8, hy + 8),
    ]
    pygame.draw.polygon(surf, outline, [(px - 2, py - 2) for px, py in head_pts])
    pygame.draw.polygon(surf, outline, [(px + 2, py + 2) for px, py in head_pts])
    pygame.draw.polygon(surf, skin, head_pts)

    # Jaw shadow & ear
    pygame.draw.polygon(
        surf,
        skin_sh,
        [
            (hx - facing * 8, hy + 2),
            (hx + facing * 3, hy + 6),
            (hx + facing * 1, hy + 11),
            (hx - facing * 7, hy + 7),
        ],
    )
    pygame.draw.circle(surf, skin_sh, (hx - facing * 3, hy + 1), 2)

    # Nose bridge, brow & focused eye
    pygame.draw.line(
        surf, outline, (hx + facing * 4, hy - 4), (hx + facing * 9, hy - 3), 2
    )
    pygame.draw.rect(surf, (255, 255, 255), (hx + facing * 5, hy - 2, 3, 2))
    pygame.draw.rect(surf, outline, (hx + facing * 6, hy - 2, 2, 2))

    # Hair & headband
    hair_pts = [
        (hx - facing * 11, hy - 3),
        (hx - facing * 8, hy - 13),
        (hx + facing * 3, hy - 14),
        (hx + facing * 11, hy - 8),
        (hx + facing * 5, hy - 6),
        (hx - facing * 4, hy - 5),
    ]
    pygame.draw.polygon(surf, outline, [(px - 1, py - 1) for px, py in hair_pts])
    pygame.draw.polygon(surf, hair, hair_pts)
    pygame.draw.line(
        surf, belt_col, (hx - facing * 10, hy - 5), (hx + facing * 10, hy - 5), 3
    )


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
    """Realistic 1:7 proportional Montenegrin Referee in folk costume."""
    outline = PALETTE["outline"]
    vest = PALETTE["ref_vest"]
    gold = PALETTE["ref_gold"]
    shirt = PALETTE["ref_shirt"]
    trousers = PALETTE["ref_trousers"]
    skin = PALETTE["skin"]
    skin_sh = PALETTE["skin_shade"]

    bob = int(math.sin(elapsed * 4.5) * 1.5)
    hip_y = y - 74 + bob
    sh_y = y - 126 + bob
    head_y = y - 146 + bob

    pygame.draw.ellipse(target, (18, 16, 20), (x - 30, y - 4, 60, 10))

    _draw_tapered_limb(target, (x - 8, hip_y), (x - 12, y - 4), 16, 10, trousers, (16, 34, 72))
    _draw_tapered_limb(target, (x + 8, hip_y), (x + 12, y - 4), 16, 10, trousers, (16, 34, 72))
    _draw_shoe(target, (x - 12, y - 4), -1)
    _draw_shoe(target, (x + 12, y - 4), 1)

    torso = [(x - 18, sh_y), (x + 18, sh_y), (x + 14, hip_y + 4), (x - 14, hip_y + 4)]
    pygame.draw.polygon(target, outline, [(px - 2, py - 2) for px, py in torso])
    pygame.draw.polygon(target, outline, [(px + 2, py + 2) for px, py in torso])
    pygame.draw.polygon(target, vest, torso)
    pygame.draw.polygon(target, shirt, [(x - 6, sh_y), (x + 6, sh_y), (x, sh_y + 26)])
    pygame.draw.line(target, gold, (x - 7, sh_y + 1), (x - 2, hip_y - 4), 2)
    pygame.draw.line(target, gold, (x + 7, sh_y + 1), (x + 2, hip_y - 4), 2)
    pygame.draw.rect(target, outline, (x - 16, hip_y - 6, 32, 11))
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
            right_hand = (x + 38, sh_y - 14)
        else:
            left_hand = (x - 38, sh_y - 14)
    elif call_state in ("FULL_POINT", "WINNER"):
        if gaze_dir >= 0:
            right_hand = (x + 22, sh_y - 44)
        else:
            left_hand = (x - 22, sh_y - 44)

    _draw_tapered_limb(target, (x - 14, sh_y + 4), left_hand, 11, 8, shirt, (195, 198, 206))
    _draw_fist(target, left_hand, -1, 5)
    _draw_tapered_limb(target, (x + 14, sh_y + 4), right_hand, 11, 8, shirt, (195, 198, 206))
    _draw_fist(target, right_hand, 1, 5)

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
    """
    Render a realistic 1:7 proportional 16-bit Neo-Geo martial artist onto an
    offscreen 280x230 canvas with muscular shading, gi folds, and strike arcs.
    """
    box_w, box_h = 280, 230
    canvas = pygame.Surface((box_w, box_h), pygame.SRCALPHA)
    cx = box_w // 2
    foot_y = box_h - 14
    d = f.facing

    suit = f.suit_color
    shade = f.shade_color
    hi = f.highlight_color
    stripe = f.stripe_color
    belt = f.belt_color
    skin = PALETTE["skin"]
    skin_sh = PALETTE["skin_shade"]
    hair = PALETTE["hair"]
    outline = PALETTE["outline"]

    atk_phase = "NONE"
    move_key = f.current_move or ""
    if f.state == "ATTACK" and move_key in MOVES:
        mv = MOVES[move_key]
        if f.state_timer < mv["startup"]:
            atk_phase = "WINDUP"
        elif f.state_timer <= mv["startup"] + mv["active"]:
            atk_phase = "STRIKE"
        else:
            atk_phase = "RECOVER"

    # Knockdown horizontal pose
    if f.state == "KNOCKDOWN":
        ky = foot_y - 16
        _draw_tapered_limb(
            canvas, (cx - d * 56, ky), (cx + d * 42, ky + 2), 22, 16, suit, shade, hi, stripe
        )
        pygame.draw.rect(canvas, belt, (cx - d * 10 - 4, ky - 10, 8, 20))
        hx, hy = int(cx - d * 64), int(ky - 4)
        pygame.draw.circle(canvas, outline, (hx, hy), 13)
        pygame.draw.circle(canvas, skin, (hx, hy), 11)
        pygame.draw.arc(canvas, hair, (hx - 11, hy - 11, 22, 18), 0, math.pi, 5)
        _blit_hd_sprite(target, canvas, f, is_reflection, 0.0)
        return

    bob = int(math.sin(f.anim_time * 8.0) * 3.0) if f.state == "IDLE" else 0
    crouch = 48 if (f.is_crouching or move_key == "SWEEP") else 0
    lean_x = 0

    if f.state == "HITSTUN":
        lean_x = -d * 16
    elif atk_phase == "WINDUP":
        lean_x = -d * 9
    elif atk_phase == "STRIKE":
        if move_key in ("PALM", "DIAG_PUNCH", "LOW_PUNCH"):
            lean_x = d * 16
        elif move_key in ("SIDE_KICK", "HIGH_KICK"):
            lean_x = -d * 18
        elif move_key == "BACK_KICK":
            lean_x = d * 20

    # Realistic 1:7 athletic proportions (~185px tall)
    hip = (cx + lean_x * 0.4, foot_y - 84 + crouch + bob)
    shoulder = (cx + lean_x, foot_y - 142 + crouch + bob)
    head = (cx + lean_x + d * 3, foot_y - 164 + crouch + bob)

    stride = int(math.sin(f.anim_time * 13.0) * 26) if f.state == "WALK" else 0
    back_knee = (hip[0] - d * (18 - stride * 0.5), hip[1] + 40 - crouch * 0.45)
    back_foot = (hip[0] - d * (28 - stride), foot_y)
    front_knee = (hip[0] + d * (20 + stride * 0.5), hip[1] + 38 - crouch * 0.45)
    front_foot = (hip[0] + d * (28 + stride), foot_y)
    front_raised = False
    back_raised = False

    if not f.on_ground and move_key != "JUMP_KICK":
        back_knee = (hip[0] - d * 22, hip[1] + 24)
        back_foot = (hip[0] - d * 28, hip[1] + 52)
        front_knee = (hip[0] + d * 26, hip[1] + 18)
        front_foot = (hip[0] + d * 20, hip[1] + 48)
        front_raised = True
        back_raised = True

    if move_key == "SIDE_KICK":
        front_raised = True
        if atk_phase == "WINDUP":
            front_knee = (hip[0] + d * 20, hip[1] - 14)
            front_foot = (hip[0] + d * 6, hip[1] + 16)
        elif atk_phase == "STRIKE":
            front_knee = (hip[0] + d * 54, hip[1] - 12)
            front_foot = (hip[0] + d * 108, hip[1] - 16)
        else:
            front_knee = (hip[0] + d * 34, hip[1] + 4)
            front_foot = (hip[0] + d * 58, hip[1] + 24)

    elif move_key == "HIGH_KICK":
        front_raised = True
        if atk_phase == "WINDUP":
            front_knee = (hip[0] + d * 18, hip[1] - 20)
            front_foot = (hip[0] + d * 4, hip[1] + 12)
        elif atk_phase == "STRIKE":
            front_knee = (hip[0] + d * 52, shoulder[1] + 4)
            front_foot = (hip[0] + d * 108, shoulder[1] - 26)
        else:
            front_knee = (hip[0] + d * 32, hip[1] - 4)
            front_foot = (hip[0] + d * 54, hip[1] + 18)

    elif move_key == "SWEEP":
        front_raised = True
        back_knee = (hip[0] - d * 14, foot_y - 14)
        back_foot = (hip[0] - d * 24, foot_y)
        if atk_phase == "STRIKE":
            front_knee = (hip[0] + d * 54, foot_y - 10)
            front_foot = (hip[0] + d * 106, foot_y - 6)
        else:
            front_knee = (hip[0] + d * 32, foot_y - 10)
            front_foot = (hip[0] + d * 60, foot_y - 4)

    elif move_key == "BACK_KICK":
        back_raised = True
        if atk_phase == "STRIKE":
            back_knee = (hip[0] - d * 54, hip[1] - 12)
            back_foot = (hip[0] - d * 108, hip[1] - 20)
        else:
            back_knee = (hip[0] - d * 28, hip[1] + 6)
            back_foot = (hip[0] - d * 54, hip[1] + 22)

    elif move_key == "JUMP_KICK":
        front_raised = True
        back_raised = True
        back_knee = (hip[0] - d * 26, hip[1] + 16)
        back_foot = (hip[0] - d * 38, hip[1] + 34)
        front_knee = (hip[0] + d * 54, hip[1] + 4)
        front_foot = (hip[0] + d * 106, hip[1] + 12)

    # 1. Trailing headband ribbons
    wave = math.sin(f.anim_time * 14.0) * 5.0
    rib1 = (head[0] - d * 28, head[1] + 4 + wave)
    rib2 = (head[0] - d * 48, head[1] + 11 - wave)
    pygame.draw.lines(
        canvas, outline, False, [(head[0] - d * 9, head[1] - 2), rib1, rib2], 6
    )
    pygame.draw.lines(
        canvas, belt, False, [(head[0] - d * 9, head[1] - 2), rib1, rib2], 3
    )

    # 2. Tapered Back Leg
    _draw_tapered_limb(canvas, hip, back_knee, 21, 16, suit, shade, hi, stripe)
    _draw_tapered_limb(canvas, back_knee, back_foot, 16, 12, suit, shade, hi, stripe)
    _draw_shoe(canvas, back_foot, -d if move_key == "BACK_KICK" else d, raised=back_raised)

    # 3. Athletic Torso (V-tapered shoulders to waist, 5-tone shading & gi folds)
    torso_pts = [
        (shoulder[0] - d * 20, shoulder[1] - 4),
        (shoulder[0] + d * 22, shoulder[1] - 4),
        (hip[0] + d * 16, hip[1] + 6),
        (hip[0] - d * 16, hip[1] + 6),
    ]
    pygame.draw.polygon(canvas, outline, [(px - 2, py - 2) for px, py in torso_pts])
    pygame.draw.polygon(canvas, outline, [(px + 2, py + 2) for px, py in torso_pts])
    pygame.draw.polygon(canvas, suit, torso_pts)

    pygame.draw.polygon(
        canvas,
        shade,
        [
            (shoulder[0] - d * 19, shoulder[1] - 2),
            (shoulder[0] - d * 4, shoulder[1] - 2),
            (hip[0] - d * 4, hip[1] + 4),
            (hip[0] - d * 15, hip[1] + 4),
        ],
    )
    pygame.draw.line(
        canvas,
        hi,
        (int(shoulder[0] + d * 15), int(shoulder[1])),
        (int(hip[0] + d * 12), int(hip[1])),
        4,
    )
    # Pectoral & gi fold lines
    pygame.draw.line(
        canvas,
        shade,
        (int(shoulder[0] + d * 2), int(shoulder[1] + 18)),
        (int(shoulder[0] + d * 16), int(shoulder[1] + 20)),
        2,
    )
    pygame.draw.line(
        canvas,
        shade,
        (int(shoulder[0] - d * 2), int(shoulder[1] + 22)),
        (int(hip[0] + d * 6), int(hip[1] - 8)),
        2,
    )
    pygame.draw.line(
        canvas,
        stripe,
        (int(shoulder[0] + d * 5), int(shoulder[1] - 2)),
        (int(hip[0] + d * 2), int(hip[1] - 2)),
        3,
    )
    # Waist belt + fluttering ends
    pygame.draw.rect(
        canvas,
        outline,
        (int(hip[0] - 19), int(hip[1] - 5), 38, 11),
        border_radius=2,
    )
    pygame.draw.rect(
        canvas,
        belt,
        (int(hip[0] - 17), int(hip[1] - 3), 34, 7),
        border_radius=2,
    )
    pygame.draw.line(
        canvas,
        outline,
        (int(hip[0] + d * 6), int(hip[1] + 2)),
        (int(hip[0] + d * 16), int(hip[1] + 28 + wave * 0.45)),
        6,
    )
    pygame.draw.line(
        canvas,
        belt,
        (int(hip[0] + d * 6), int(hip[1] + 2)),
        (int(hip[0] + d * 16), int(hip[1] + 28 + wave * 0.45)),
        3,
    )

    # 4. Tapered Front Leg
    _draw_tapered_limb(canvas, hip, front_knee, 22, 17, suit, shade, hi, stripe)
    _draw_tapered_limb(canvas, front_knee, front_foot, 17, 12, suit, shade, hi, stripe)
    _draw_shoe(canvas, front_foot, d, raised=front_raised)

    # 5. Realistic 1:7 Sculpted Head & Neck
    _draw_sculpted_head(canvas, head, d, belt)

    # 6. Tapered Arms & Fists kinematics
    rear_elbow = (shoulder[0] - d * 11, shoulder[1] + 24)
    rear_hand = (shoulder[0] + d * 15, shoulder[1] + 12)
    lead_elbow = (shoulder[0] + d * 14, shoulder[1] + 26)
    lead_hand = (shoulder[0] + d * 36, shoulder[1] + 16)

    if f.state == "BLOCK":
        rear_elbow = (shoulder[0] + d * 6, shoulder[1] + 16)
        rear_hand = (shoulder[0] + d * 22, shoulder[1] - 14)
        lead_elbow = (shoulder[0] + d * 16, shoulder[1] + 20)
        lead_hand = (shoulder[0] + d * 28, shoulder[1] - 8)

    elif move_key == "JAB":
        if atk_phase == "WINDUP":
            lead_elbow = (shoulder[0] - d * 9, shoulder[1] + 16)
            lead_hand = (shoulder[0] + d * 14, shoulder[1] + 6)
        elif atk_phase == "STRIKE":
            lead_elbow = (shoulder[0] + d * 42, shoulder[1] + 2)
            lead_hand = (shoulder[0] + d * 84, shoulder[1])
        else:
            lead_elbow = (shoulder[0] + d * 22, shoulder[1] + 12)
            lead_hand = (shoulder[0] + d * 48, shoulder[1] + 8)

    elif move_key == "PALM":
        if atk_phase == "WINDUP":
            lead_elbow = (shoulder[0] - d * 15, shoulder[1] + 14)
            lead_hand = (shoulder[0] + d * 6, shoulder[1] + 8)
        elif atk_phase == "STRIKE":
            lead_elbow = (shoulder[0] + d * 48, shoulder[1] + 6)
            lead_hand = (shoulder[0] + d * 94, shoulder[1] + 4)
        else:
            lead_elbow = (shoulder[0] + d * 24, shoulder[1] + 14)
            lead_hand = (shoulder[0] + d * 52, shoulder[1] + 10)

    elif move_key == "DIAG_PUNCH":
        if atk_phase == "WINDUP":
            lead_elbow = (shoulder[0] - d * 10, shoulder[1] + 26)
            lead_hand = (shoulder[0] + d * 12, shoulder[1] + 24)
        elif atk_phase == "STRIKE":
            lead_elbow = (shoulder[0] + d * 44, shoulder[1] - 16)
            lead_hand = (shoulder[0] + d * 88, shoulder[1] - 42)
        else:
            lead_elbow = (shoulder[0] + d * 24, shoulder[1] - 2)
            lead_hand = (shoulder[0] + d * 50, shoulder[1] - 14)

    elif move_key == "LOW_PUNCH":
        if atk_phase == "STRIKE":
            lead_elbow = (shoulder[0] + d * 44, shoulder[1] + 18)
            lead_hand = (shoulder[0] + d * 88, shoulder[1] + 28)

    _draw_tapered_limb(canvas, shoulder, rear_elbow, 15, 12, suit, shade, hi)
    _draw_tapered_limb(canvas, rear_elbow, rear_hand, 12, 9, skin, skin_sh, PALETTE["skin_hi"])
    _draw_fist(canvas, rear_hand, d, 6)

    _draw_tapered_limb(canvas, shoulder, lead_elbow, 16, 13, suit, shade, hi)
    _draw_tapered_limb(canvas, lead_elbow, lead_hand, 13, 10, skin, skin_sh, PALETTE["skin_hi"])
    _draw_fist(canvas, lead_hand, d, 7)

    # 7. Crisp arcade motion-blur crescent & shockwave ring during strike
    if atk_phase == "STRIKE":
        if move_key in ("JAB", "PALM", "LOW_PUNCH"):
            tip = (int(lead_hand[0]), int(lead_hand[1]))
            pygame.draw.arc(
                canvas,
                (255, 250, 210),
                (tip[0] - 24, tip[1] - 20, 48, 40),
                -0.8 if d == 1 else math.pi - 0.8,
                0.8 if d == 1 else math.pi + 0.8,
                4,
            )
            if move_key == "PALM":
                pygame.draw.circle(canvas, (255, 235, 140), tip, 18, 2)
        elif move_key == "DIAG_PUNCH":
            tip = (int(lead_hand[0]), int(lead_hand[1]))
            pygame.draw.line(
                canvas,
                (255, 245, 190),
                (int(shoulder[0] + d * 24), int(shoulder[1] + 6)),
                tip,
                4,
            )
            pygame.draw.circle(canvas, (255, 235, 140), tip, 18, 2)
        elif move_key in ("SIDE_KICK", "HIGH_KICK", "SWEEP", "JUMP_KICK"):
            tip = (int(front_foot[0]), int(front_foot[1]))
            pygame.draw.arc(
                canvas,
                (255, 250, 215),
                (tip[0] - 30, tip[1] - 26, 60, 52),
                -0.9 if d == 1 else math.pi - 0.9,
                0.9 if d == 1 else math.pi + 0.9,
                5,
            )
        elif move_key == "BACK_KICK":
            tip = (int(back_foot[0]), int(back_foot[1]))
            pygame.draw.arc(
                canvas,
                (255, 250, 215),
                (tip[0] - 30, tip[1] - 26, 60, 52),
                math.pi - 0.9 if d == 1 else -0.9,
                math.pi + 0.9 if d == 1 else 0.9,
                5,
            )

    angle = f.flip_angle if f.state == "FLIP" else 0.0
    _blit_hd_sprite(target, canvas, f, is_reflection, angle)


def _blit_hd_sprite(
    target: pygame.Surface,
    canvas: pygame.Surface,
    f: Fighter,
    is_reflection: bool,
    angle: float,
) -> None:
    x = int(f.x)
    y = int(f.y)

    if is_reflection:
        alpha = 42
        flipped = pygame.transform.flip(canvas, False, True)
        flipped.set_alpha(alpha)
        rect = flipped.get_rect(midtop=(x, FLOOR_Y - 10))
        target.blit(flipped, rect.topleft)
        return

    if abs(angle) > 1.0:
        rot = pygame.transform.rotate(canvas, angle)
        rect = rot.get_rect(center=(x, y - 88))
        target.blit(rot, rect.topleft)
    else:
        rect = canvas.get_rect(midbottom=(x, y + 14))
        target.blit(canvas, rect.topleft)
