"""
High-definition 16-bit articulated martial artist renderer for KungFu Montenegro.
Draws crisp, dark-outlined, 3-tone shaded martial artists (~150px tall in 1280x720)
with anatomical limbs (shoulders, elbows, wrists, hips, knees, ankles), 3-phase
attack kinematics (windup, full extension with motion-blur crescent, recovery),
and 360-degree somersault rotation.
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
    stripe_col: tuple[int, int, int] | None = None,
) -> None:
    """Draw a crisp 16-bit shaded capsule limb with dark outline and optional stripe."""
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

    # Outer dark outline polygon + endcaps
    out_pts = [
        (x1 + nx * ohw, y1 + ny * ohw),
        (x2 + nx * ohw, y2 + ny * ohw),
        (x2 - nx * ohw, y2 - ny * ohw),
        (x1 - nx * ohw, y1 - ny * ohw),
    ]
    pygame.draw.polygon(surf, PALETTE["outline"], out_pts)
    pygame.draw.circle(surf, PALETTE["outline"], (int(x1), int(y1)), int(ohw))
    pygame.draw.circle(surf, PALETTE["outline"], (int(x2), int(y2)), int(ohw))

    # Main limb fill
    in_pts = [
        (x1 + nx * hw, y1 + ny * hw),
        (x2 + nx * hw, y2 + ny * hw),
        (x2 - nx * hw, y2 - ny * hw),
        (x1 - nx * hw, y1 - ny * hw),
    ]
    pygame.draw.polygon(surf, main_col, in_pts)
    pygame.draw.circle(surf, main_col, (int(x1), int(y1)), int(hw))
    pygame.draw.circle(surf, main_col, (int(x2), int(y2)), int(hw))

    # Lower-edge shading
    sh_pts = [
        (x1 - nx * (hw * 0.25), y1 - ny * (hw * 0.25)),
        (x2 - nx * (hw * 0.25), y2 - ny * (hw * 0.25)),
        (x2 - nx * hw, y2 - ny * hw),
        (x1 - nx * hw, y1 - ny * hw),
    ]
    pygame.draw.polygon(surf, shade_col, sh_pts)

    # Optional Bruce Lee / martial arts side stripe
    if stripe_col is not None:
        pygame.draw.line(
            surf,
            stripe_col,
            (int(x1 + nx * (hw * 0.35)), int(y1 + ny * (hw * 0.35))),
            (int(x2 + nx * (hw * 0.35)), int(y2 + ny * (hw * 0.35))),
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


def render_fighter_hd(
    target: pygame.Surface, f: Fighter, is_reflection: bool = False
) -> None:
    """
    Render a crisp HD 16-bit martial artist onto an offscreen 220x200 sprite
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

    # Determine attack phase: "WINDUP", "STRIKE", or "RECOVER"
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
        _draw_outlined_limb(canvas, (cx - d * 48, ky), (cx + d * 36, ky + 2), 20, suit, shade, stripe)
        # Belt
        pygame.draw.rect(canvas, belt, (cx - d * 10 - 4, ky - 10, 8, 20))
        # Head on ground
        hx, hy = int(cx - d * 56), int(ky - 4)
        pygame.draw.circle(canvas, outline, (hx, hy), 15)
        pygame.draw.circle(canvas, skin, (hx, hy), 13)
        pygame.draw.arc(canvas, hair, (hx - 13, hy - 13, 26, 20), 0, math.pi, 6)
        _blit_hd_sprite(target, canvas, f, is_reflection, 0.0)
        return

    # Base joint coordinates relative to (cx, foot_y)
    bob = int(math.sin(f.anim_time * 8.0) * 3.0) if f.state == "IDLE" else 0
    crouch = 44 if (f.is_crouching or move_key == "SWEEP") else 0
    lean_x = 0

    if f.state == "HITSTUN":
        lean_x = -d * 14
    elif atk_phase == "WINDUP":
        lean_x = -d * 8
    elif atk_phase == "STRIKE":
        if move_key in ("PALM", "DIAG_PUNCH", "LOW_PUNCH"):
            lean_x = d * 14
        elif move_key in ("SIDE_KICK", "HIGH_KICK"):
            lean_x = -d * 16
        elif move_key == "BACK_KICK":
            lean_x = d * 18

    hip = (cx + lean_x * 0.4, foot_y - 72 + crouch + bob)
    shoulder = (cx + lean_x, foot_y - 122 + crouch + bob)
    head = (cx + lean_x + d * 3, foot_y - 144 + crouch + bob)

    # Legs & Feet kinematics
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
        # Strikes behind (-d)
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

    # 1. Trailing headband ribbons (behind head)
    wave = math.sin(f.anim_time * 14.0) * 5.0
    rib1 = (head[0] - d * 26, head[1] + 4 + wave)
    rib2 = (head[0] - d * 42, head[1] + 10 - wave)
    pygame.draw.lines(
        canvas, outline, False, [(head[0] - d * 10, head[1] - 2), rib1, rib2], 7
    )
    pygame.draw.lines(
        canvas, belt, False, [(head[0] - d * 10, head[1] - 2), rib1, rib2], 4
    )

    # 2. Back leg
    _draw_outlined_limb(canvas, hip, back_knee, 16, suit, shade, stripe)
    _draw_outlined_limb(canvas, back_knee, back_foot, 14, suit, shade, stripe)
    _draw_fist_or_foot(canvas, back_foot, 7, (36, 38, 48), (18, 20, 26))

    # 3. Torso (shaded gi / Bruce Lee jumpsuit)
    torso_pts = [
        (shoulder[0] - d * 16, shoulder[1] - 4),
        (shoulder[0] + d * 18, shoulder[1] - 4),
        (hip[0] + d * 14, hip[1] + 6),
        (hip[0] - d * 14, hip[1] + 6),
    ]
    pygame.draw.polygon(canvas, outline, [(px - 2, py - 2) for px, py in torso_pts])
    pygame.draw.polygon(canvas, outline, [(px + 2, py + 2) for px, py in torso_pts])
    pygame.draw.polygon(canvas, suit, torso_pts)
    # Highlight & shadow strips on torso
    pygame.draw.line(
        canvas,
        hi,
        (int(shoulder[0] + d * 12), int(shoulder[1])),
        (int(hip[0] + d * 10), int(hip[1])),
        4,
    )
    pygame.draw.line(
        canvas,
        stripe,
        (int(shoulder[0] - d * 8), int(shoulder[1])),
        (int(hip[0] - d * 7), int(hip[1])),
        4,
    )
    # Waist belt + hanging knot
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
        belt,
        (int(hip[0] + d * 6), int(hip[1] + 2)),
        (int(hip[0] + d * 12), int(hip[1] + 22 + wave * 0.4)),
        4,
    )

    # 4. Front leg
    _draw_outlined_limb(canvas, hip, front_knee, 17, suit, shade, stripe)
    _draw_outlined_limb(canvas, front_knee, front_foot, 15, suit, shade, stripe)
    _draw_fist_or_foot(canvas, front_foot, 7, (36, 38, 48), (18, 20, 26))

    # 5. Head, hair, headband, and eye
    hx, hy = int(head[0]), int(head[1])
    pygame.draw.circle(canvas, outline, (hx, hy), 16)
    pygame.draw.circle(canvas, skin_sh, (hx, hy), 14)
    pygame.draw.circle(canvas, skin, (hx + d * 2, hy - 1), 12)
    # Martial arts hair + headband
    pygame.draw.arc(canvas, hair, (hx - 14, hy - 15, 28, 22), 0, math.pi, 8)
    pygame.draw.line(canvas, belt, (hx - 13, hy - 5), (hx + 13, hy - 5), 4)
    # Focused eye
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
        # Classic IK Rising Diagonal Uppercut / Punch!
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

    # Rear arm
    _draw_outlined_limb(canvas, shoulder, rear_elbow, 13, suit, shade)
    _draw_outlined_limb(canvas, rear_elbow, rear_hand, 11, skin, skin_sh)
    _draw_fist_or_foot(canvas, rear_hand, 6, skin, skin_sh)

    # Lead arm
    _draw_outlined_limb(canvas, shoulder, lead_elbow, 14, suit, shade)
    _draw_outlined_limb(canvas, lead_elbow, lead_hand, 12, skin, skin_sh)
    _draw_fist_or_foot(canvas, lead_hand, 7, skin, skin_sh)

    # 7. Crisp arcade motion-blur crescent during active strike frames!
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
        elif move_key == "DIAG_PUNCH":
            tip = (int(lead_hand[0]), int(lead_hand[1]))
            pygame.draw.line(
                canvas,
                (255, 245, 190),
                (int(shoulder[0] + d * 24), int(shoulder[1] + 6)),
                tip,
                4,
            )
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
