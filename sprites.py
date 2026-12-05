"""
High-definition 16-bit articulated martial artist and Montenegrin Referee renderer.
Features 3-tone cel-shading, dark outlines, lapel/collar details, muscular limb
contours, 3-phase attack kinematics, shockwave rings, and an animated Referee in
traditional Montenegrin folk costume.
"""

from __future__ import annotations

import math
import pygame

from config import FLOOR_Y, MOVES, PALETTE
from fighter import Fighter


def _draw_outlined_limb(
    surf: pygame.Surface,
    p1: tuple[float, float],
    p2: tuple[float, float],
    width: int,
    main_col: tuple[int, int, int],
    shade_col: tuple[int, int, int],
    hi_col: tuple[int, int, int] | None = None,
    stripe_col: tuple[int, int, int] | None = None,
) -> None:
    """Draw a crisp 16-bit 3-tone shaded capsule limb with dark outline."""
    x1, y1 = p1
    x2, y2 = p2
    dx = x2 - x1
    dy = y2 - y1
    length = math.hypot(dx, dy)
    if length < 0.5:
        pygame.draw.circle(surf, PALETTE["outline"], (int(x1), int(y1)), width // 2 + 2)
        pygame.draw.circle(surf, main_col, (int(x1), int(y1)), width // 2)
        return

    nx = -dy / length
    ny = dx / length
    hw = width * 0.5
    ohw = hw + 2.0

    # Outer dark outline
    out_pts = [
        (x1 + nx * ohw, y1 + ny * ohw),
        (x2 + nx * ohw, y2 + ny * ohw),
        (x2 - nx * ohw, y2 - ny * ohw),
        (x1 - nx * ohw, y1 - ny * ohw),
    ]
    pygame.draw.polygon(surf, PALETTE["outline"], out_pts)
    pygame.draw.circle(surf, PALETTE["outline"], (int(x1), int(y1)), int(ohw))
    pygame.draw.circle(surf, PALETTE["outline"], (int(x2), int(y2)), int(ohw))

    # Primary base fill
    in_pts = [
        (x1 + nx * hw, y1 + ny * hw),
        (x2 + nx * hw, y2 + ny * hw),
        (x2 - nx * hw, y2 - ny * hw),
        (x1 - nx * hw, y1 - ny * hw),
    ]
    pygame.draw.polygon(surf, main_col, in_pts)
    pygame.draw.circle(surf, main_col, (int(x1), int(y1)), int(hw))
    pygame.draw.circle(surf, main_col, (int(x2), int(y2)), int(hw))

    # Deep shadow band on lower edge
    sh_pts = [
        (x1 - nx * (hw * 0.22), y1 - ny * (hw * 0.22)),
        (x2 - nx * (hw * 0.22), y2 - ny * (hw * 0.22)),
        (x2 - nx * hw, y2 - ny * hw),
        (x1 - nx * hw, y1 - ny * hw),
    ]
    pygame.draw.polygon(surf, shade_col, sh_pts)

    # Top highlight ridge
    if hi_col is not None:
        pygame.draw.line(
            surf,
            hi_col,
            (int(x1 + nx * (hw * 0.58)), int(y1 + ny * (hw * 0.58))),
            (int(x2 + nx * (hw * 0.58)), int(y2 + ny * (hw * 0.58))),
            2,
        )

    # Side stripe
    if stripe_col is not None:
        pygame.draw.line(
            surf,
            stripe_col,
            (int(x1 + nx * (hw * 0.18)), int(y1 + ny * (hw * 0.18))),
            (int(x2 + nx * (hw * 0.18)), int(y2 + ny * (hw * 0.18))),
            2,
        )


def _draw_fist_or_foot(
    surf: pygame.Surface,
    pos: tuple[float, float],
    radius: int,
    fill_col: tuple[int, int, int],
    shade_col: tuple[int, int, int],
) -> None:
    cx, cy = int(pos[0]), int(pos[1])
    pygame.draw.circle(surf, PALETTE["outline"], (cx, cy), radius + 2)
    pygame.draw.circle(surf, shade_col, (cx, cy), radius)
    pygame.draw.circle(surf, fill_col, (cx - 1, cy - 1), max(2, radius - 2))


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
    """
    Draw the arena Referee in traditional Montenegrin attire (crnogorska nosnja:
    red dzamadan vest with gold trim, white shirt, navy trousers, Montenegrin cap)
    who tracks the fighters and raises his arm for Half/Full Point calls.
    """
    outline = PALETTE["outline"]
    vest = PALETTE["ref_vest"]
    gold = PALETTE["ref_gold"]
    shirt = PALETTE["ref_shirt"]
    trousers = PALETTE["ref_trousers"]
    skin = PALETTE["skin"]
    skin_sh = PALETTE["skin_shade"]

    bob = int(math.sin(elapsed * 4.5) * 1.5)
    hip_y = y - 62 + bob
    sh_y = y - 108 + bob
    head_y = y - 128 + bob

    # Ground shadow
    pygame.draw.ellipse(target, (18, 16, 20), (x - 28, y - 4, 56, 10))

    # Boots & Navy Trousers
    _draw_outlined_limb(target, (x - 8, hip_y), (x - 12, y - 4), 13, trousers, (16, 34, 72))
    _draw_outlined_limb(target, (x + 8, hip_y), (x + 12, y - 4), 13, trousers, (16, 34, 72))
    _draw_fist_or_foot(target, (x - 12, y - 3), 6, (26, 24, 24), (14, 12, 12))
    _draw_fist_or_foot(target, (x + 12, y - 3), 6, (26, 24, 24), (14, 12, 12))

    # White shirt + Crimson Montenegrin Dzamadan vest + Gold sash
    torso = [(x - 16, sh_y), (x + 16, sh_y), (x + 13, hip_y + 4), (x - 13, hip_y + 4)]
    pygame.draw.polygon(target, outline, [(px - 2, py - 2) for px, py in torso])
    pygame.draw.polygon(target, outline, [(px + 2, py + 2) for px, py in torso])
    pygame.draw.polygon(target, vest, torso)
    # White shirt V-front & gold embroidery trim
    pygame.draw.polygon(target, shirt, [(x - 5, sh_y), (x + 5, sh_y), (x, sh_y + 22)])
    pygame.draw.line(target, gold, (x - 6, sh_y + 1), (x - 2, hip_y - 4), 2)
    pygame.draw.line(target, gold, (x + 6, sh_y + 1), (x + 2, hip_y - 4), 2)
    # Gold/red waist sash
    pygame.draw.rect(target, outline, (x - 15, hip_y - 6, 30, 10))
    pygame.draw.rect(target, gold, (x - 13, hip_y - 4, 26, 6))

    # Head + Traditional Montenegrin Cap (crnogorska kapa: black band + crimson top)
    hx = x + gaze_dir * 2
    pygame.draw.circle(target, outline, (hx, head_y), 14)
    pygame.draw.circle(target, skin_sh, (hx, head_y), 12)
    pygame.draw.circle(target, skin, (hx + gaze_dir, head_y - 1), 10)
    # Mustache & eyes
    pygame.draw.line(target, (48, 36, 32), (hx - 5, head_y + 4), (hx + 5, head_y + 4), 2)
    pygame.draw.rect(target, outline, (hx + gaze_dir * 4 - 2, head_y - 3, 3, 2))
    # Montenegrin cap
    pygame.draw.rect(target, (20, 20, 24), (hx - 12, head_y - 16, 24, 6))
    pygame.draw.rect(target, vest, (hx - 11, head_y - 20, 22, 5))
    pygame.draw.line(target, gold, (hx - 11, head_y - 16), (hx + 11, head_y - 16), 1)

    # Arms: neutral behind back, or raised for Half Point (45 deg) / Full Point (vertical)
    left_hand = (x - 18, hip_y - 6)
    right_hand = (x + 18, hip_y - 6)
    if call_state == "HALF_POINT":
        if gaze_dir >= 0:
            right_hand = (x + 34, sh_y - 12)
        else:
            left_hand = (x - 34, sh_y - 12)
    elif call_state in ("FULL_POINT", "WINNER"):
        if gaze_dir >= 0:
            right_hand = (x + 20, sh_y - 38)
        else:
            left_hand = (x - 20, sh_y - 38)

    _draw_outlined_limb(target, (x - 14, sh_y + 4), left_hand, 10, shirt, (195, 198, 206))
    _draw_fist_or_foot(target, left_hand, 5, skin, skin_sh)
    _draw_outlined_limb(target, (x + 14, sh_y + 4), right_hand, 10, shirt, (195, 198, 206))
    _draw_fist_or_foot(target, right_hand, 5, skin, skin_sh)

    # Speech bubble callout when referee awards points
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
    Render a crisp HD 16-bit martial artist onto an offscreen 260x210 sprite
    canvas (allowing clean 360-degree somersault rotation and floor reflection).
    """
    box_w, box_h = 260, 210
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
        _draw_outlined_limb(
            canvas, (cx - d * 48, ky), (cx + d * 36, ky + 2), 20, suit, shade, hi, stripe
        )
        pygame.draw.rect(canvas, belt, (cx - d * 10 - 4, ky - 10, 8, 20))
        hx, hy = int(cx - d * 56), int(ky - 4)
        pygame.draw.circle(canvas, outline, (hx, hy), 15)
        pygame.draw.circle(canvas, skin, (hx, hy), 13)
        pygame.draw.arc(canvas, hair, (hx - 13, hy - 13, 26, 20), 0, math.pi, 6)
        _blit_hd_sprite(target, canvas, f, is_reflection, 0.0)
        return

    bob = int(math.sin(f.anim_time * 8.0) * 3.0) if f.state == "IDLE" else 0
    crouch = 44 if (f.is_crouching or move_key == "SWEEP") else 0
    lean_x = 0

    if f.state == "HITSTUN":
        lean_x = -d * 14
    elif atk_phase == "WINDUP":
        lean_x = -d * 8
    elif atk_phase == "STRIKE":
        if move_key in ("PALM", "DIAG_PUNCH", "LOW_PUNCH"):
            lean_x = d * 15
        elif move_key in ("SIDE_KICK", "HIGH_KICK"):
            lean_x = -d * 16
        elif move_key == "BACK_KICK":
            lean_x = d * 18

    hip = (cx + lean_x * 0.4, foot_y - 72 + crouch + bob)
    shoulder = (cx + lean_x, foot_y - 122 + crouch + bob)
    head = (cx + lean_x + d * 3, foot_y - 144 + crouch + bob)

    stride = int(math.sin(f.anim_time * 13.0) * 22) if f.state == "WALK" else 0
    back_knee = (hip[0] - d * (16 - stride * 0.5), hip[1] + 34 - crouch * 0.4)
    back_foot = (hip[0] - d * (24 - stride), foot_y)
    front_knee = (hip[0] + d * (18 + stride * 0.5), hip[1] + 32 - crouch * 0.4)
    front_foot = (hip[0] + d * (24 + stride), foot_y)

    if not f.on_ground and move_key != "JUMP_KICK":
        back_knee = (hip[0] - d * 20, hip[1] + 22)
        back_foot = (hip[0] - d * 26, hip[1] + 46)
        front_knee = (hip[0] + d * 24, hip[1] + 16)
        front_foot = (hip[0] + d * 18, hip[1] + 42)

    if move_key == "SIDE_KICK":
        if atk_phase == "WINDUP":
            front_knee = (hip[0] + d * 18, hip[1] - 12)
            front_foot = (hip[0] + d * 6, hip[1] + 14)
        elif atk_phase == "STRIKE":
            front_knee = (hip[0] + d * 48, hip[1] - 10)
            front_foot = (hip[0] + d * 98, hip[1] - 14)
        else:
            front_knee = (hip[0] + d * 30, hip[1] + 4)
            front_foot = (hip[0] + d * 52, hip[1] + 22)

    elif move_key == "HIGH_KICK":
        if atk_phase == "WINDUP":
            front_knee = (hip[0] + d * 16, hip[1] - 18)
            front_foot = (hip[0] + d * 4, hip[1] + 10)
        elif atk_phase == "STRIKE":
            front_knee = (hip[0] + d * 46, shoulder[1] + 4)
            front_foot = (hip[0] + d * 98, shoulder[1] - 24)
        else:
            front_knee = (hip[0] + d * 28, hip[1] - 4)
            front_foot = (hip[0] + d * 48, hip[1] + 16)

    elif move_key == "SWEEP":
        back_knee = (hip[0] - d * 12, foot_y - 12)
        back_foot = (hip[0] - d * 22, foot_y)
        if atk_phase == "STRIKE":
            front_knee = (hip[0] + d * 48, foot_y - 10)
            front_foot = (hip[0] + d * 96, foot_y - 6)
        else:
            front_knee = (hip[0] + d * 28, foot_y - 10)
            front_foot = (hip[0] + d * 54, foot_y - 4)

    elif move_key == "BACK_KICK":
        if atk_phase == "STRIKE":
            back_knee = (hip[0] - d * 48, hip[1] - 10)
            back_foot = (hip[0] - d * 98, hip[1] - 18)
        else:
            back_knee = (hip[0] - d * 26, hip[1] + 6)
            back_foot = (hip[0] - d * 48, hip[1] + 20)

    elif move_key == "JUMP_KICK":
        back_knee = (hip[0] - d * 24, hip[1] + 14)
        back_foot = (hip[0] - d * 34, hip[1] + 30)
        front_knee = (hip[0] + d * 48, hip[1] + 4)
        front_foot = (hip[0] + d * 96, hip[1] + 12)

    # 1. Trailing headband ribbons
    wave = math.sin(f.anim_time * 14.0) * 5.0
    rib1 = (head[0] - d * 28, head[1] + 4 + wave)
    rib2 = (head[0] - d * 46, head[1] + 11 - wave)
    pygame.draw.lines(
        canvas, outline, False, [(head[0] - d * 10, head[1] - 2), rib1, rib2], 7
    )
    pygame.draw.lines(
        canvas, belt, False, [(head[0] - d * 10, head[1] - 2), rib1, rib2], 4
    )

    # 2. Back leg
    _draw_outlined_limb(canvas, hip, back_knee, 16, suit, shade, hi, stripe)
    _draw_outlined_limb(canvas, back_knee, back_foot, 14, suit, shade, hi, stripe)
    _draw_fist_or_foot(canvas, back_foot, 7, (36, 38, 48), (18, 20, 26))

    # 3. Torso with 3-tone shading & gi lapel / jumpsuit collar
    torso_pts = [
        (shoulder[0] - d * 17, shoulder[1] - 4),
        (shoulder[0] + d * 19, shoulder[1] - 4),
        (hip[0] + d * 14, hip[1] + 6),
        (hip[0] - d * 14, hip[1] + 6),
    ]
    pygame.draw.polygon(canvas, outline, [(px - 2, py - 2) for px, py in torso_pts])
    pygame.draw.polygon(canvas, outline, [(px + 2, py + 2) for px, py in torso_pts])
    pygame.draw.polygon(canvas, suit, torso_pts)

    # Back shade wedge & front highlight wedge
    pygame.draw.polygon(
        canvas,
        shade,
        [
            (shoulder[0] - d * 16, shoulder[1] - 2),
            (shoulder[0] - d * 4, shoulder[1] - 2),
            (hip[0] - d * 4, hip[1] + 4),
            (hip[0] - d * 13, hip[1] + 4),
        ],
    )
    pygame.draw.line(
        canvas,
        hi,
        (int(shoulder[0] + d * 13), int(shoulder[1])),
        (int(hip[0] + d * 10), int(hip[1])),
        4,
    )
    # Gi lapel / side stripe
    pygame.draw.line(
        canvas,
        stripe,
        (int(shoulder[0] + d * 4), int(shoulder[1] - 2)),
        (int(hip[0] + d * 2), int(hip[1] - 2)),
        3,
    )
    # Waist belt + dual fluttering belt ends
    pygame.draw.rect(
        canvas,
        outline,
        (int(hip[0] - 17), int(hip[1] - 5), 34, 11),
        border_radius=2,
    )
    pygame.draw.rect(
        canvas,
        belt,
        (int(hip[0] - 15), int(hip[1] - 3), 30, 7),
        border_radius=2,
    )
    pygame.draw.line(
        canvas,
        outline,
        (int(hip[0] + d * 6), int(hip[1] + 2)),
        (int(hip[0] + d * 14), int(hip[1] + 25 + wave * 0.45)),
        6,
    )
    pygame.draw.line(
        canvas,
        belt,
        (int(hip[0] + d * 6), int(hip[1] + 2)),
        (int(hip[0] + d * 14), int(hip[1] + 25 + wave * 0.45)),
        3,
    )

    # 4. Front leg
    _draw_outlined_limb(canvas, hip, front_knee, 17, suit, shade, hi, stripe)
    _draw_outlined_limb(canvas, front_knee, front_foot, 15, suit, shade, hi, stripe)
    _draw_fist_or_foot(canvas, front_foot, 7, (36, 38, 48), (18, 20, 26))

    # 5. Head, hair, headband, brow & eye
    hx, hy = int(head[0]), int(head[1])
    pygame.draw.circle(canvas, outline, (hx, hy), 16)
    pygame.draw.circle(canvas, skin_sh, (hx, hy), 14)
    pygame.draw.circle(canvas, skin, (hx + d * 2, hy - 1), 12)
    pygame.draw.arc(canvas, hair, (hx - 14, hy - 15, 28, 22), 0, math.pi, 8)
    pygame.draw.line(canvas, belt, (hx - 13, hy - 5), (hx + 13, hy - 5), 4)
    pygame.draw.rect(canvas, outline, (hx + d * 6, hy - 2, 4, 3))

    # 6. Arms & Fists kinematics
    rear_elbow = (shoulder[0] - d * 10, shoulder[1] + 20)
    rear_hand = (shoulder[0] + d * 14, shoulder[1] + 10)
    lead_elbow = (shoulder[0] + d * 12, shoulder[1] + 22)
    lead_hand = (shoulder[0] + d * 32, shoulder[1] + 14)

    if f.state == "BLOCK":
        rear_elbow = (shoulder[0] + d * 6, shoulder[1] + 14)
        rear_hand = (shoulder[0] + d * 20, shoulder[1] - 12)
        lead_elbow = (shoulder[0] + d * 14, shoulder[1] + 18)
        lead_hand = (shoulder[0] + d * 26, shoulder[1] - 6)

    elif move_key == "JAB":
        if atk_phase == "WINDUP":
            lead_elbow = (shoulder[0] - d * 8, shoulder[1] + 14)
            lead_hand = (shoulder[0] + d * 12, shoulder[1] + 6)
        elif atk_phase == "STRIKE":
            lead_elbow = (shoulder[0] + d * 38, shoulder[1] + 2)
            lead_hand = (shoulder[0] + d * 76, shoulder[1])
        else:
            lead_elbow = (shoulder[0] + d * 20, shoulder[1] + 10)
            lead_hand = (shoulder[0] + d * 44, shoulder[1] + 8)

    elif move_key == "PALM":
        if atk_phase == "WINDUP":
            lead_elbow = (shoulder[0] - d * 14, shoulder[1] + 12)
            lead_hand = (shoulder[0] + d * 6, shoulder[1] + 8)
        elif atk_phase == "STRIKE":
            lead_elbow = (shoulder[0] + d * 44, shoulder[1] + 6)
            lead_hand = (shoulder[0] + d * 86, shoulder[1] + 4)
        else:
            lead_elbow = (shoulder[0] + d * 22, shoulder[1] + 12)
            lead_hand = (shoulder[0] + d * 48, shoulder[1] + 10)

    elif move_key == "DIAG_PUNCH":
        if atk_phase == "WINDUP":
            lead_elbow = (shoulder[0] - d * 10, shoulder[1] + 24)
            lead_hand = (shoulder[0] + d * 10, shoulder[1] + 22)
        elif atk_phase == "STRIKE":
            lead_elbow = (shoulder[0] + d * 40, shoulder[1] - 14)
            lead_hand = (shoulder[0] + d * 80, shoulder[1] - 36)
        else:
            lead_elbow = (shoulder[0] + d * 22, shoulder[1] - 2)
            lead_hand = (shoulder[0] + d * 46, shoulder[1] - 12)

    elif move_key == "LOW_PUNCH":
        if atk_phase == "STRIKE":
            lead_elbow = (shoulder[0] + d * 40, shoulder[1] + 16)
            lead_hand = (shoulder[0] + d * 80, shoulder[1] + 24)

    _draw_outlined_limb(canvas, shoulder, rear_elbow, 13, suit, shade, hi)
    _draw_outlined_limb(canvas, rear_elbow, rear_hand, 11, skin, skin_sh)
    _draw_fist_or_foot(canvas, rear_hand, 6, skin, skin_sh)

    _draw_outlined_limb(canvas, shoulder, lead_elbow, 14, suit, shade, hi)
    _draw_outlined_limb(canvas, lead_elbow, lead_hand, 12, skin, skin_sh)
    _draw_fist_or_foot(canvas, lead_hand, 7, skin, skin_sh)

    # 7. Crisp arcade motion-blur crescent & shockwave ring during strike
    if atk_phase == "STRIKE":
        if move_key in ("JAB", "PALM", "LOW_PUNCH"):
            tip = (int(lead_hand[0]), int(lead_hand[1]))
            pygame.draw.arc(
                canvas,
                (255, 250, 210),
                (tip[0] - 22, tip[1] - 18, 44, 36),
                -0.8 if d == 1 else math.pi - 0.8,
                0.8 if d == 1 else math.pi + 0.8,
                4,
            )
            if move_key == "PALM":
                pygame.draw.circle(canvas, (255, 235, 140), tip, 16, 2)
        elif move_key == "DIAG_PUNCH":
            tip = (int(lead_hand[0]), int(lead_hand[1]))
            pygame.draw.line(
                canvas,
                (255, 245, 190),
                (int(shoulder[0] + d * 24), int(shoulder[1] + 6)),
                tip,
                4,
            )
            pygame.draw.circle(canvas, (255, 235, 140), tip, 16, 2)
        elif move_key in ("SIDE_KICK", "HIGH_KICK", "SWEEP", "JUMP_KICK"):
            tip = (int(front_foot[0]), int(front_foot[1]))
            pygame.draw.arc(
                canvas,
                (255, 250, 215),
                (tip[0] - 28, tip[1] - 24, 56, 48),
                -0.9 if d == 1 else math.pi - 0.9,
                0.9 if d == 1 else math.pi + 0.9,
                5,
            )
        elif move_key == "BACK_KICK":
            tip = (int(back_foot[0]), int(back_foot[1]))
            pygame.draw.arc(
                canvas,
                (255, 250, 215),
                (tip[0] - 28, tip[1] - 24, 56, 48),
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
        alpha = 48
        flipped = pygame.transform.flip(canvas, False, True)
        flipped.set_alpha(alpha)
        rect = flipped.get_rect(midtop=(x, FLOOR_Y - 10))
        target.blit(flipped, rect.topleft)
        return

    if abs(angle) > 1.0:
        rot = pygame.transform.rotate(canvas, angle)
        rect = rot.get_rect(center=(x, y - 76))
        target.blit(rot, rect.topleft)
    else:
        rect = canvas.get_rect(midbottom=(x, y + 14))
        target.blit(canvas, rect.topleft)
