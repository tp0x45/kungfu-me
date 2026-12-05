"""
Slices the fighter sprite sheet in assets/sprite/ (or assets/sprites/),
exports each detected pose to docs/sliced_poses/, and saves a labeled
contact sheet at docs/sliced_poses_grid.png for visual inspection.
"""

from __future__ import annotations

import os
import pygame

import sprites
from config import PALETTE


def main() -> None:
    os.makedirs("docs/sliced_poses", exist_ok=True)
    pygame.init()
    pygame.display.set_mode((1, 1), pygame.NOFRAME)
    pygame.font.init()

    bank = sprites._NeoGeoSpriteBank()
    print(f"Sprite bank loaded: {bank._loaded} | Pose count: {len(bank.poses)}")

    if not bank.poses:
        print("No poses found. Check assets/sprite/ or assets/sprites/.")
        pygame.quit()
        return

    cell_w, cell_h = 260, 250
    cols = min(3, len(bank.poses))
    rows = (len(bank.poses) + cols - 1) // cols
    grid = pygame.Surface((cols * cell_w, rows * cell_h))
    grid.fill((24, 28, 44))

    font_lbl = pygame.font.SysFont("monospace", 16, bold=True)

    for idx, pose in enumerate(bank.poses):
        out_file = os.path.join("docs", "sliced_poses", f"pose_{idx:02d}.png")
        pygame.image.save(pose, out_file)

        r = idx // cols
        c = idx % cols
        x0 = c * cell_w
        y0 = r * cell_h

        cell_bg = pygame.Surface((cell_w - 8, cell_h - 8))
        cell_bg.fill((220, 224, 232))
        grid.blit(cell_bg, (x0 + 4, y0 + 4))

        # Ground baseline inside each preview cell
        base_y = y0 + cell_h - 24
        pygame.draw.line(grid, (200, 50, 50), (x0 + 12, base_y), (x0 + cell_w - 12, base_y), 2)

        rect = pose.get_rect(midbottom=(x0 + cell_w // 2, base_y))
        grid.blit(pose, rect.topleft)

        pw, ph = pose.get_size()
        info = f"#{idx} ({pw}x{ph})"
        tag = font_lbl.render(info, True, PALETTE["text_gold"])
        pygame.draw.rect(grid, (12, 14, 24), (x0 + 8, y0 + 8, tag.get_width() + 12, 24))
        grid.blit(tag, (x0 + 14, y0 + 11))
        print(f"Saved {out_file} -> size={pw}x{ph}")

    grid_path = os.path.join("docs", "sliced_poses_grid.png")
    pygame.image.save(grid, grid_path)
    print(f"Saved contact sheet: {grid_path}")
    pygame.quit()


if __name__ == "__main__":
    main()