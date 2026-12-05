"""
Generates 1280x720 HD gameplay screenshots of all 4 Montenegrin stages, the IK+
Ball Deflection Bonus Round, conceptual combat & architecture diagrams, and the
256x256 desktop launcher icon into docs/.
"""

from __future__ import annotations

import os
import pygame

from bonus import IncomingBall
from config import MOVES, PALETTE, STAGES
from main import KungFuMontenegroGame


def _generate_app_icon() -> None:
    """Render a crisp 256x256 desktop launcher icon."""
    icon = pygame.Surface((256, 256), pygame.SRCALPHA)
    # Dark navy & gold emblem background
    pygame.draw.rect(icon, (18, 22, 42), (12, 12, 232, 232), border_radius=44)
    pygame.draw.rect(icon, PALETTE["hud_border"], (12, 12, 232, 232), 6, border_radius=44)
    # Rising Adriatic sun disc
    pygame.draw.circle(icon, (232, 102, 52), (128, 128), 76)
    pygame.draw.circle(icon, (255, 212, 71), (128, 128), 54)
    # Stylized martial arts fist emblem
    pygame.draw.rect(icon, PALETTE["outline"], (88, 92, 80, 72), border_radius=14)
    pygame.draw.rect(icon, PALETTE["p1_suit"], (93, 97, 70, 62), border_radius=11)
    for fx in (104, 120, 136, 152):
        pygame.draw.line(icon, PALETTE["outline"], (fx, 97), (fx, 124), 3)
    pygame.draw.line(icon, PALETTE["outline"], (93, 126), (163, 126), 4)
    # Crimson Montenegrin belt band
    pygame.draw.rect(icon, (196, 32, 42), (76, 168, 104, 16), border_radius=4)
    pygame.image.save(icon, "docs/kungfu-me-icon.png")


def _generate_conceptual_combat_diagram() -> None:
    """Render a conceptual diagram of the IK 8-way input + frame timing pipeline."""
    surf = pygame.Surface((1120, 500))
    surf.fill((14, 18, 30))
    font_h = pygame.font.SysFont("monospace", 22, bold=True)
    font_b = pygame.font.SysFont("monospace", 15, bold=True)
    font_s = pygame.font.SysFont("monospace", 13)

    title = font_h.render(
        "KUNGFU MONTENEGRO - CONCEPTUAL COMBAT & FRAME TIMING MODEL",
        True,
        PALETTE["text_gold"],
    )
    surf.blit(title, (560 - title.get_width() // 2, 18))

    # Left panel: IK 8-Way + Fire Directional Rose
    pygame.draw.rect(surf, (24, 30, 52), (40, 70, 490, 390), border_radius=8)
    pygame.draw.rect(surf, PALETTE["hud_border"], (40, 70, 490, 390), 2, border_radius=8)
    surf.blit(font_b.render("1. IK 8-WAY DIRECTIONAL + FIRE MATRIX", True, PALETTE["text_gold"]), (62, 86))

    cx, cy = 285, 275
    pygame.draw.circle(surf, (44, 54, 88), (cx, cy), 86, 2)
    pygame.draw.line(surf, (80, 96, 140), (cx - 95, cy), (cx + 95, cy), 2)
    pygame.draw.line(surf, (80, 96, 140), (cx, cy - 95), (cx, cy + 95), 2)
    pygame.draw.circle(surf, PALETTE["p1_suit"], (cx, cy), 18)
    surf.blit(font_s.render("FIRE=JAB", True, (255, 255, 255)), (cx - 32, cy + 22))

    labels = [
        (cx - 42, cy - 122, "UP: Jump (75ms buf)", (160, 220, 255)),
        (cx + 68, cy - 96, "UP+FWD: Front Flip", (120, 240, 160)),
        (cx + 68, cy - 76, "  +FIRE: Diag Punch", (255, 212, 71)),
        (cx - 228, cy - 96, "UP+BACK: Backflip", (120, 240, 160)),
        (cx + 102, cy - 10, "FWD+FIRE: Palm (1.0)", (255, 212, 71)),
        (cx - 235, cy - 10, "BACK+FIRE: Back Kick", (255, 160, 120)),
        (cx - 66, cy + 104, "DOWN: Low Guard / Sweep", (160, 220, 255)),
    ]
    for lx, ly, txt, col in labels:
        surf.blit(font_s.render(txt, True, col), (lx, ly))

    # Right panel: 3-Phase Attack Frame Timeline & Guard Rules
    pygame.draw.rect(surf, (24, 30, 52), (560, 70, 520, 390), border_radius=8)
    pygame.draw.rect(surf, PALETTE["hud_border"], (560, 70, 520, 390), 2, border_radius=8)
    surf.blit(font_b.render("2. 3-PHASE STRIKE KINEMATICS & GUARD", True, PALETTE["text_gold"]), (582, 86))

    phases = [
        (585, 130, 130, 54, "WINDUP", "60-130 ms", (70, 110, 175)),
        (725, 130, 175, 54, "ACTIVE HITBOX", "100-140 ms + Arc", (215, 65, 65)),
        (910, 130, 145, 54, "RECOVERY", "140-240 ms", (75, 145, 95)),
    ]
    for px, py, pw, ph, ptitle, psub, pcol in phases:
        pygame.draw.rect(surf, pcol, (px, py, pw, ph), border_radius=5)
        surf.blit(font_s.render(ptitle, True, (255, 255, 255)), (px + 10, py + 8))
        surf.blit(font_s.render(psub, True, (240, 240, 240)), (px + 10, py + 28))

    rules = [
        "HIGH / MID GUARD: Neutral IDLE or Walking Back blocks front strikes.",
        "LOW GUARD:        Holding DOWN (Crouch) blocks Low Sweeps & Low Punches.",
        "SIDE SWITCH:      Front Somersault lands behind opponent -> unblockable!",
        "HIT-STOP & SHAKE: 35-55 ms freeze frame + screen shake on clean impact.",
        "REFEREE CALLS:    0.5 pt (Half Point) vs 1.0 pt (Full Point + Reset).",
    ]
    for idx, rule in enumerate(rules):
        surf.blit(font_s.render(rule, True, (225, 232, 245)), (585, 215 + idx * 42))

    pygame.image.save(surf, "docs/conceptual_combat_diagram.png")


def main() -> None:
    os.makedirs("docs", exist_ok=True)
    _generate_app_icon()
    _generate_conceptual_combat_diagram()

    game = KungFuMontenegroGame(headless=True)

    # 1. Title Menu screenshot
    game.renderer.set_stage(0)
    game.renderer.render_menu(
        game.screen,
        game.p1,
        game.p2,
        1.2,
        game.menu_options,
        0,
        "1280x720",
        game.sound.mode_label,
    )
    pygame.image.save(game.screen, "docs/screenshot_menu.png")

    # 2. Render each of the 4 Montenegrin stages in full 1280x720 HD with Referee
    poses = [
        ("HIGH_KICK", "1P TOUR - STAGE 1"),
        ("DIAG_PUNCH", "1P TOUR - STAGE 2"),
        ("SIDE_KICK", "1P TOUR - STAGE 3"),
        ("JUMP_KICK", "1P TOUR - STAGE 4"),
    ]
    for idx, stage in enumerate(STAGES):
        game.renderer.set_stage(idx)
        game._apply_tour_belt(idx)
        game.p1.reset_position()
        game.p2.reset_position()
        game.p1.x = 555.0
        game.p2.x = 675.0
        move_key, label = poses[idx]
        if move_key == "JUMP_KICK":
            game.p1.y -= 68
        game.p1.start_attack(move_key)
        game.p1.update(MOVES[move_key]["startup"] + 0.02, game.p2)
        game.renderer.set_referee_call("FULL_POINT", "FULL POINT!", 1.4)
        game.renderer.spawn_hit_sparks(632, 470, 1, blocked=False)
        game.renderer.render_fight(
            game.screen,
            game.p1,
            game.p2,
            48.0 - idx * 5,
            2.4 + idx,
            label,
            "SFX + MUSIC",
            belt_name=game.p1_belt_name,
        )
        fname = f"docs/stage_{idx + 1}_{stage['id'].lower()}.png"
        pygame.image.save(game.screen, fname)

    # 3. Bonus Round screenshot
    game.renderer.set_stage(0)
    game.start_bonus_round(from_tour=False)
    game.p1.state = "BLOCK"
    game.p1.facing = -1
    b1 = IncomingBall(side=-1, high=True, speed=460.0)
    b1.x = game.p1.x - 95
    b2 = IncomingBall(side=1, high=False, speed=480.0)
    b2.x = game.p1.x + 210
    game.bonus.balls = [b1, b2]
    game.bonus.deflected_count = 7
    game.renderer.banner_timer = 0.0
    game.renderer.render_bonus(
        game.screen, game.p1, game.bonus, 3.2, "SFX + MUSIC"
    )
    pygame.image.save(game.screen, "docs/screenshot_bonus.png")

    # 4. Hitbox / Hurtbox diagram on City Kvart stage
    game.renderer.set_stage(3)
    game.p1.reset_position()
    game.p2.reset_position()
    game.p1.x = 555.0
    game.p2.x = 675.0
    game.p1.start_attack("DIAG_PUNCH")
    game.p1.update(MOVES["DIAG_PUNCH"]["startup"] + 0.02, game.p2)
    game.renderer.render_fight(
        game.screen,
        game.p1,
        game.p2,
        33.0,
        5.4,
        "1P TOUR - STAGE 4",
        "SFX + MUSIC",
        belt_name="BLACK BELT",
        show_hitboxes=True,
    )
    pygame.image.save(game.screen, "docs/diagram_hitboxes.png")

    # 5. Architecture Diagram
    arch = pygame.Surface((1120, 480))
    arch.fill((16, 18, 32))
    font_h = pygame.font.SysFont("monospace", 22, bold=True)
    font_b = pygame.font.SysFont("monospace", 15, bold=True)
    font_s = pygame.font.SysFont("monospace", 13)

    title = font_h.render("KUNGFU MONTENEGRO (kungfu-me) v0.6.0 - ARCHITECTURE", True, (255, 212, 71))
    arch.blit(title, (560 - title.get_width() // 2, 20))

    boxes = [
        (430, 72, 260, 74, "main.py", "Tour, Bonus & Match Loop", "Belt Ranks & State FSM"),
        (60, 205, 230, 88, "config.py", "1280x720 HD & IK Moves", "4 MNE Stages, Belts"),
        (335, 205, 230, 88, "fighter.py", "IK Combat & 75ms Buffer", "Flips, Diag Punch, Guard"),
        (610, 205, 230, 88, "bonus.py", "IK+ Ball Deflect Mode", "High/Low Guard Reflexes"),
        (885, 205, 195, 88, "audio.py", "FM + Plucked Synth", "Gong, Kiai, 7/8 Groove"),
        (250, 345, 270, 84, "sprites.py", "Tapered 4-Tone Sprites", "Fighters + MNE Referee"),
        (600, 345, 270, 84, "renderer.py", "1280x720 MNE Arenas", "Water Reflections & HUD"),
    ]

    for target_x in (175, 450, 725, 982):
        pygame.draw.line(arch, (120, 140, 180), (560, 146), (target_x, 205), 2)
    pygame.draw.line(arch, (120, 140, 180), (560, 146), (385, 345), 2)
    pygame.draw.line(arch, (120, 140, 180), (560, 146), (735, 345), 2)

    for bx, by, bw, bh, mod, sub1, sub2 in boxes:
        pygame.draw.rect(arch, (28, 34, 58), (bx, by, bw, bh), border_radius=6)
        pygame.draw.rect(arch, (212, 175, 55), (bx, by, bw, bh), 2, border_radius=6)
        arch.blit(font_b.render(mod, True, (255, 212, 71)), (bx + 14, by + 12))
        arch.blit(font_s.render(sub1, True, (240, 240, 240)), (bx + 14, by + 38))
        arch.blit(font_s.render(sub2, True, (165, 180, 210)), (bx + 14, by + 58))

    pygame.image.save(arch, "docs/architecture_diagram.png")
    pygame.quit()
    print("Generated v0.6.0 docs assets and icon in docs/.")


if __name__ == "__main__":
    main()
