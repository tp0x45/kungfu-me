"""
Generates real gameplay screenshots of all 4 Montenegrin stages, plus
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

    poses = [
        ("HIGH_KICK", "1P TOUR - STAGE 1"),
        ("PALM", "1P TOUR - STAGE 2"),
        ("SIDE_KICK", "1P TOUR - STAGE 3"),
        ("JUMP_KICK", "1P TOUR - STAGE 4"),
    ]
    for idx, stage in enumerate(STAGES):
        game.renderer.set_stage(idx)
        game.p1.reset_position()
        game.p2.reset_position()
        game.p1.x = 276.0
        game.p2.x = 336.0
        move_key, label = poses[idx]
        if move_key == "JUMP_KICK":
            game.p1.y -= 34
        game.p1.start_attack(move_key)
        game.p1.update(MOVES[move_key]["startup"] + 0.02, game.p2)
        game.renderer.spawn_hit_sparks(316, 232, 1, blocked=False)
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

    hb = game.p1.get_active_hitbox()
    hurt1 = game.p1.get_hurtbox()
    hurt2 = game.p2.get_hurtbox()
    pygame.draw.rect(game.renderer.canvas, (80, 220, 120), hurt1, 2)
    pygame.draw.rect(game.renderer.canvas, (80, 220, 120), hurt2, 2)
    if hb:
        pygame.draw.rect(game.renderer.canvas, (255, 70, 70), hb, 2)
    game.renderer._blit_scaled(game.screen)
    pygame.image.save(game.screen, "docs/diagram_hitboxes.png")

    arch = pygame.Surface((960, 420))
    arch.fill((16, 18, 32))
    font_h = pygame.font.SysFont("monospace", 20, bold=True)
    font_b = pygame.font.SysFont("monospace", 14, bold=True)
    font_s = pygame.font.SysFont("monospace", 12)

    title = font_h.render("KUNGFU MONTENEGRO (kungfu-me) - ARCHITECTURE", True, (255, 212, 71))
    arch.blit(title, (480 - title.get_width() // 2, 18))

    boxes = [
        (370, 62, 220, 68, "main.py", "Tour & Match State", "Arrows (P1) / WASD (P2)"),
        (60, 185, 220, 82, "config.py", "Stages & IK Moves", "4 MNE Stages, MOVES"),
        (370, 185, 220, 82, "fighter.py", "IK Combat & Flips", "Somersaults, Reverse Kick"),
        (680, 185, 220, 82, "renderer.py", "16-Bit MNE Arenas", "Parallax, Reflections, HUD"),
        (215, 305, 220, 76, "sprites.py", "2x Pixel-Art Bank", "Outlined Shaded Poses"),
        (525, 305, 220, 76, "audio.py", "NumPy PCM Synth", "Gong, Kiai, 7/8 Groove"),
    ]

    pygame.draw.line(arch, (120, 140, 180), (480, 130), (170, 185), 2)
    pygame.draw.line(arch, (120, 140, 180), (480, 130), (480, 185), 2)
    pygame.draw.line(arch, (120, 140, 180), (480, 130), (790, 185), 2)
    pygame.draw.line(arch, (120, 140, 180), (790, 267), (325, 305), 2)
    pygame.draw.line(arch, (120, 140, 180), (480, 130), (635, 305), 2)

    for bx, by, bw, bh, mod, sub1, sub2 in boxes:
        pygame.draw.rect(arch, (28, 34, 58), (bx, by, bw, bh), border_radius=6)
        pygame.draw.rect(arch, (212, 175, 55), (bx, by, bw, bh), 2, border_radius=6)
        arch.blit(font_b.render(mod, True, (255, 212, 71)), (bx + 14, by + 10))
        arch.blit(font_s.render(sub1, True, (240, 240, 240)), (bx + 14, by + 34))
        arch.blit(font_s.render(sub2, True, (165, 180, 210)), (bx + 14, by + 52))

    pygame.image.save(arch, "docs/architecture_diagram.png")
    pygame.quit()
    print("Generated docs assets in docs/.")


if __name__ == "__main__":
    main()
