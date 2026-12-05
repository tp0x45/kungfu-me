"""
Generates 1280x720 HD gameplay screenshots of all 4 Montenegrin stages, plus
hitbox and architecture diagrams into docs/ for README.md and MANUAL.md.
"""

from __future__ import annotations

import os
import pygame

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

    # 2. Render each of the 4 Montenegrin stages in full 1280x720 HD
    poses = [
        ("HIGH_KICK", "1P TOUR - STAGE 1"),
        ("DIAG_PUNCH", "1P TOUR - STAGE 2"),
        ("SIDE_KICK", "1P TOUR - STAGE 3"),
        ("JUMP_KICK", "1P TOUR - STAGE 4"),
    ]
    for idx, stage in enumerate(STAGES):
        game.renderer.set_stage(idx)
        game.p1.reset_position()
        game.p2.reset_position()
        game.p1.x = 555.0
        game.p2.x = 675.0
        move_key, label = poses[idx]
        if move_key == "JUMP_KICK":
            game.p1.y -= 68
        game.p1.start_attack(move_key)
        game.p1.update(MOVES[move_key]["startup"] + 0.02, game.p2)
        game.renderer.spawn_hit_sparks(632, 470, 1, blocked=False)
        game.renderer.render_fight(
            game.screen,
            game.p1,
            game.p2,
            48.0 - idx * 5,
            2.4 + idx,
            label,
            "SFX + MUSIC",
        )
        fname = f"docs/stage_{idx + 1}_{stage['id'].lower()}.png"
        pygame.image.save(game.screen, fname)

    # 3. Hitbox / Hurtbox diagram on City Kvart stage
    game.renderer.render_fight(
        game.screen,
        game.p1,
        game.p2,
        33.0,
        5.4,
        "1P TOUR - STAGE 4",
        "SFX + MUSIC",
        show_hitboxes=True,
    )
    pygame.image.save(game.screen, "docs/diagram_hitboxes.png")

    # 4. Architecture Diagram
    arch = pygame.Surface((1120, 460))
    arch.fill((16, 18, 32))
    font_h = pygame.font.SysFont("monospace", 22, bold=True)
    font_b = pygame.font.SysFont("monospace", 15, bold=True)
    font_s = pygame.font.SysFont("monospace", 13)

    title = font_h.render("KUNGFU MONTENEGRO (kungfu-me) v0.4.0 - HD ARCHITECTURE", True, (255, 212, 71))
    arch.blit(title, (560 - title.get_width() // 2, 20))

    boxes = [
        (430, 72, 260, 74, "main.py", "Tour & Match State", "Arrows (P1) / WASD (P2)"),
        (80, 205, 260, 88, "config.py", "1280x720 HD & IK Moves", "4 MNE Stages, MOVES"),
        (430, 205, 260, 88, "fighter.py", "IK Combat & 70ms Buffer", "Flips, Diag Punch, Back Kick"),
        (780, 205, 260, 88, "renderer.py", "1280x720 MNE Arenas", "Jadran/Skadar/Durmitor/PG"),
        (250, 340, 260, 82, "sprites.py", "Articulated HD Fighters", "3-Phase Limbs & Motion Arcs"),
        (610, 340, 260, 82, "audio.py", "NumPy PCM Synth", "Gong, Kiai, 7/8 Groove"),
    ]

    pygame.draw.line(arch, (120, 140, 180), (560, 146), (210, 205), 2)
    pygame.draw.line(arch, (120, 140, 180), (560, 146), (560, 205), 2)
    pygame.draw.line(arch, (120, 140, 180), (560, 146), (910, 205), 2)
    pygame.draw.line(arch, (120, 140, 180), (910, 293), (380, 340), 2)
    pygame.draw.line(arch, (120, 140, 180), (560, 146), (740, 340), 2)

    for bx, by, bw, bh, mod, sub1, sub2 in boxes:
        pygame.draw.rect(arch, (28, 34, 58), (bx, by, bw, bh), border_radius=6)
        pygame.draw.rect(arch, (212, 175, 55), (bx, by, bw, bh), 2, border_radius=6)
        arch.blit(font_b.render(mod, True, (255, 212, 71)), (bx + 16, by + 12))
        arch.blit(font_s.render(sub1, True, (240, 240, 240)), (bx + 16, by + 38))
        arch.blit(font_s.render(sub2, True, (165, 180, 210)), (bx + 16, by + 58))

    pygame.image.save(arch, "docs/architecture_diagram.png")
    pygame.quit()
    print("Generated 1280x720 HD docs assets in docs/.")


if __name__ == "__main__":
    main()
