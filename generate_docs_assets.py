"""
Generates 1280x720 HD gameplay screenshots of all 4 Montenegrin stages, the IK+
Ball Deflection Bonus Round, and hitbox/architecture diagrams into docs/.
"""

from __future__ import annotations

import os
import pygame

from bonus import IncomingBall
from config import MOVES, STAGES
from main import KungFuMontenegroGame


def main() -> None:
    os.makedirs("docs", exist_ok=True)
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

    title = font_h.render("KUNGFU MONTENEGRO (kungfu-me) v0.5.0 - ARCHITECTURE", True, (255, 212, 71))
    arch.blit(title, (560 - title.get_width() // 2, 20))

    boxes = [
        (430, 72, 260, 74, "main.py", "Tour, Bonus & Match Loop", "Belt Ranks & State FSM"),
        (60, 205, 230, 88, "config.py", "1280x720 HD & IK Moves", "4 MNE Stages, Belts"),
        (335, 205, 230, 88, "fighter.py", "IK Combat & 75ms Buffer", "Flips, Diag Punch, Guard"),
        (610, 205, 230, 88, "bonus.py", "IK+ Ball Deflect Mode", "High/Low Guard Reflexes"),
        (885, 205, 195, 88, "audio.py", "NumPy PCM Synth", "Gong, Kiai, 7/8 Groove"),
        (250, 345, 270, 84, "sprites.py", "Cel-Shaded HD Sprites", "Fighters + MNE Referee"),
        (600, 345, 270, 84, "renderer.py", "1280x720 MNE Arenas", "Parallax, HUD, [F1]/[F2]"),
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
    print("Generated v0.5.0 docs assets in docs/.")


if __name__ == "__main__":
    main()
