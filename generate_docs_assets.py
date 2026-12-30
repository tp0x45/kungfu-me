"""
Documentation diagrams, sliced pose previews, desktop icon, and sample gameplay
screenshots generator for KungFu Montenegro (kungfu-me v1.1.2).
"""

from __future__ import annotations

import os
import pygame

from config import (
    BASE_HEIGHT,
    BASE_WIDTH,
    FIGHTER_OUTFITS,
    GAME_TITLE,
    PALETTE,
    VERSION,
    resource_path,
)
from fighter import Fighter
from renderer import ArcadeRenderer
from sprites import _get_bank, _get_referee_bank, bake_bundled_sprite_cache, preload_sprites

DEFAULT_POSE_META: list[tuple[str, str]] = [
    ("STANCE", "Pose 00: Fighting Stance"),
    ("JAB", "Pose 01: Straight Punch"),
    ("DIAG_PUNCH", "Pose 02: Rising Diagonal Punch"),
    ("HIGH_KICK", "Pose 03: High Roundhouse Kick"),
    ("SWEEP", "Pose 04: Low Foot Sweep"),
    ("BLOCK", "Pose 05: Defensive Guard Block"),
]


def _ensure_dirs() -> tuple[str, str, str]:
    diag_dir = resource_path(os.path.join("docs", "diagrams"))
    shot_dir = resource_path(os.path.join("docs", "screenshots"))
    pose_dir = resource_path(os.path.join("docs", "sliced_poses"))
    os.makedirs(diag_dir, exist_ok=True)
    os.makedirs(shot_dir, exist_ok=True)
    os.makedirs(pose_dir, exist_ok=True)
    return diag_dir, shot_dir, pose_dir


def _generate_icon() -> None:
    """Generate 256x256 PNG application icon for desktop menu and window titlebar."""
    icon = pygame.Surface((256, 256), pygame.SRCALPHA)
    splash_path = None
    for rel in ("assets/splash.png", "assets/splash.jpg", "assets/splash.jpeg"):
        cand = resource_path(rel)
        if os.path.isfile(cand):
            splash_path = cand
            break

    if splash_path is not None:
        raw = pygame.image.load(splash_path)
        w, h = raw.get_size()
        side = min(w, h)
        crop = raw.subsurface(((w - side) // 2, 0, side, side)).copy()
        icon = pygame.transform.smoothscale(crop, (256, 256))
    else:
        icon.fill((16, 18, 34))
        pygame.draw.rect(icon, PALETTE["hud_border"], (8, 8, 240, 240), 10, border_radius=28)
        f_ic = pygame.font.SysFont("monospace", 92, bold=True)
        lbl = f_ic.render("KF", True, PALETTE["text_gold"])
        icon.blit(lbl, (128 - lbl.get_width() // 2, 128 - lbl.get_height() // 2))

    docs_icon = resource_path(os.path.join("docs", "kungfu-me-icon.png"))
    assets_icon = resource_path(os.path.join("assets", "icon.png"))
    os.makedirs(os.path.dirname(docs_icon), exist_ok=True)
    os.makedirs(os.path.dirname(assets_icon), exist_ok=True)
    pygame.image.save(icon, docs_icon)
    pygame.image.save(icon, assets_icon)


def _draw_box(
    surf: pygame.Surface,
    rect: pygame.Rect,
    title: str,
    subtitle: str,
    fill: tuple[int, int, int],
    border: tuple[int, int, int],
    font_title: pygame.font.Font,
    font_sub: pygame.font.Font,
) -> None:
    pygame.draw.rect(surf, fill, rect, border_radius=8)
    pygame.draw.rect(surf, border, rect, width=2, border_radius=8)
    t_lbl = font_title.render(title, True, PALETTE["text_gold"])
    s_lbl = font_sub.render(subtitle, True, PALETTE["text_light"])
    surf.blit(t_lbl, (rect.x + 14, rect.y + 10))
    surf.blit(s_lbl, (rect.x + 14, rect.y + 38))


def _draw_arrow(
    surf: pygame.Surface,
    start: tuple[int, int],
    end: tuple[int, int],
    color: tuple[int, int, int] = (212, 175, 55),
) -> None:
    pygame.draw.line(surf, color, start, end, 3)
    dx = end[0] - start[0]
    dy = end[1] - start[1]
    length = max(1.0, (dx * dx + dy * dy) ** 0.5)
    ux, uy = dx / length, dy / length
    px, py = -uy, ux
    tip_left = (int(end[0] - ux * 10 + px * 6), int(end[1] - uy * 10 + py * 6))
    tip_right = (int(end[0] - ux * 10 - px * 6), int(end[1] - uy * 10 - py * 6))
    pygame.draw.polygon(surf, color, [end, tip_left, tip_right])


def _generate_diagrams(diag_dir: str) -> None:
    f_big = pygame.font.SysFont("monospace", 28, bold=True)
    f_box = pygame.font.SysFont("monospace", 18, bold=True)
    f_sub = pygame.font.SysFont("monospace", 14, bold=False)

    arch = pygame.Surface((1280, 720))
    arch.fill((12, 14, 26))
    hdr = f_big.render(f"{GAME_TITLE} v{VERSION} - SYSTEM ARCHITECTURE", True, PALETTE["text_gold"])
    arch.blit(hdr, (40, 24))

    b_main = pygame.Rect(60, 95, 340, 120)
    b_cfg = pygame.Rect(470, 95, 340, 120)
    b_prac = pygame.Rect(880, 95, 340, 120)

    b_fight = pygame.Rect(60, 295, 340, 130)
    b_spr = pygame.Rect(470, 295, 340, 130)
    b_rend = pygame.Rect(880, 295, 340, 130)

    b_aud = pygame.Rect(140, 505, 300, 115)
    b_pad = pygame.Rect(490, 505, 300, 115)
    b_bon = pygame.Rect(840, 505, 300, 115)

    _draw_box(arch, b_main, "main.py", "Splash, game loop & belt cycles", (22, 28, 48), PALETTE["hud_border"], f_box, f_sub)
    _draw_box(arch, b_cfg, "config.py", "8 stages, tour, belts & moves", (22, 28, 48), PALETTE["hud_border"], f_box, f_sub)
    _draw_box(arch, b_prac, "practice.py", "8 drills & wrapped HUD", (22, 28, 48), PALETTE["hud_border"], f_box, f_sub)
    _draw_box(arch, b_fight, "fighter.py", "Physics, guard, flips & cycle AI", (26, 36, 58), (110, 195, 255), f_box, f_sub)
    _draw_box(arch, b_spr, "sprites.py", "M/F banks, referee & user cache", (26, 36, 58), (110, 195, 255), f_box, f_sub)
    _draw_box(arch, b_rend, "renderer.py", "1280x720 canvas & HUD scores", (26, 36, 58), (110, 195, 255), f_box, f_sub)
    _draw_box(arch, b_aud, "audio.py", "Retro SFX & synth loop", (24, 44, 38), (120, 225, 165), f_box, f_sub)
    _draw_box(arch, b_pad, "gamepad.py", "USB/BT controller polling", (24, 44, 38), (120, 225, 165), f_box, f_sub)
    _draw_box(arch, b_bon, "scores.py", "Persistent JSON high scores", (24, 44, 38), (120, 225, 165), f_box, f_sub)

    _draw_arrow(arch, (400, 155), (470, 155))
    _draw_arrow(arch, (810, 155), (880, 155))
    _draw_arrow(arch, (230, 215), (230, 295))
    _draw_arrow(arch, (640, 215), (640, 295))
    _draw_arrow(arch, (1050, 215), (1050, 295))
    _draw_arrow(arch, (230, 425), (290, 505))
    _draw_arrow(arch, (400, 360), (470, 360))
    _draw_arrow(arch, (810, 360), (880, 360))
    _draw_arrow(arch, (990, 425), (990, 505))

    pygame.image.save(arch, os.path.join(diag_dir, "architecture.png"))

    anim = pygame.Surface((1280, 720))
    anim.fill((14, 14, 24))
    anim.blit(f_big.render("SPRITE PIPELINE & GENDER BANK CONCEPT", True, PALETTE["text_gold"]), (40, 24))

    s1 = pygame.Rect(60, 100, 350, 220)
    s2 = pygame.Rect(465, 100, 350, 220)
    s3 = pygame.Rect(870, 100, 350, 220)
    s4 = pygame.Rect(180, 395, 420, 220)
    s5 = pygame.Rect(680, 395, 420, 220)

    _draw_box(anim, s1, "1. Source Sheets", "fighter_p1.png / fighter_f1.png / referee.png", (24, 28, 46), PALETTE["hud_border"], f_box, f_sub)
    _draw_box(anim, s2, "2. Alpha & Component Slice", "Flood-clear + connected poses", (24, 28, 46), PALETTE["hud_border"], f_box, f_sub)
    _draw_box(anim, s3, "3. Disk Cache (~/.cache)", "Keyed by size + mtime", (24, 28, 46), PALETTE["hud_border"], f_box, f_sub)
    _draw_box(anim, s4, "4. Suit & Hair Recolor", "5 outfits + M/F hair palettes", (28, 34, 56), (125, 225, 255), f_box, f_sub)
    _draw_box(anim, s5, "5. Hitbox & Pose Sync", "Identical combat frames for M & F", (28, 34, 56), (125, 225, 255), f_box, f_sub)

    _draw_arrow(anim, (410, 210), (465, 210))
    _draw_arrow(anim, (815, 210), (870, 210))
    _draw_arrow(anim, (1045, 320), (890, 395))
    _draw_arrow(anim, (680, 505), (600, 505))

    pygame.image.save(anim, os.path.join(diag_dir, "sprite_animation_concept.png"))

    aud = pygame.Surface((1280, 720))
    aud.fill((12, 16, 24))
    aud.blit(f_big.render("COMBAT, REFEREE & AUDIO EVENT PIPELINE", True, PALETTE["text_gold"]), (40, 24))

    e1 = pygame.Rect(70, 130, 320, 140)
    e2 = pygame.Rect(480, 130, 320, 140)
    e3 = pygame.Rect(890, 130, 320, 140)
    e4 = pygame.Rect(260, 380, 340, 150)
    e5 = pygame.Rect(680, 380, 340, 150)

    _draw_box(aud, e1, "Input & Cycle AI", "Keyboard, Pad or Belt Cycle AI", (22, 30, 48), PALETTE["hud_border"], f_box, f_sub)
    _draw_box(aud, e2, "Hitbox Resolution", "Clash parry, block, 0.5 / 1.0 pt", (22, 30, 48), PALETTE["hud_border"], f_box, f_sub)
    _draw_box(aud, e3, "Referee & Sparks", "HALF_POINT / FULL_POINT / WINNER", (22, 30, 48), PALETTE["hud_border"], f_box, f_sub)
    _draw_box(aud, e4, "RetroSoundEngine", "SFX + MUSIC / SFX ONLY / MUTED", (22, 46, 38), (120, 225, 165), f_box, f_sub)
    _draw_box(aud, e5, "Screen Shake & HUD", "Hitstop, orbs, PTS & BEST", (22, 46, 38), (120, 225, 165), f_box, f_sub)

    _draw_arrow(aud, (390, 200), (480, 200))
    _draw_arrow(aud, (800, 200), (890, 200))
    _draw_arrow(aud, (640, 270), (430, 380))
    _draw_arrow(aud, (1050, 270), (850, 380))

    pygame.image.save(aud, os.path.join(diag_dir, "audio_pipeline.png"))


def _generate_sliced_previews(pose_dir: str) -> None:
    f_lbl = pygame.font.SysFont("monospace", 16, bold=True)
    docs_root = os.path.dirname(pose_dir)
    grid_path = os.path.join(docs_root, "sliced_poses_grid.png")

    for gender, tag in (("M", "male"), ("F", "female")):
        bank = _get_bank(gender)
        poses = bank.poses if bank is not None else []
        count = len(poses)
        if count == 0:
            continue

        grid_w = max(600, count * 220 + 40)
        grid = pygame.Surface((grid_w, 290))
        grid.fill((20, 22, 34))

        for idx, surf in enumerate(poses):
            if idx < len(DEFAULT_POSE_META):
                move_key, _ = DEFAULT_POSE_META[idx]
            else:
                move_key = "POSE"

            cell = pygame.Surface((200, 240), pygame.SRCALPHA)
            cell.fill((34, 38, 56, 255))
            pygame.draw.rect(cell, PALETTE["hud_border"], (0, 0, 200, 240), 2)

            fit_w = min(176, surf.get_width())
            fit_h = min(176, surf.get_height())
            if fit_w != surf.get_width() or fit_h != surf.get_height():
                scaled = pygame.transform.smoothscale(surf, (max(1, fit_w), max(1, fit_h)))
            else:
                scaled = surf
            cell.blit(scaled, (100 - scaled.get_width() // 2, 195 - scaled.get_height()))
            cell.blit(f_lbl.render(f"{tag.upper()} #{idx}", True, PALETTE["text_gold"]), (10, 8))
            cell.blit(f_lbl.render(move_key, True, PALETTE["text_light"]), (10, 212))

            single_name = f"{tag}_{idx:02d}_{move_key.lower()}.png"
            pygame.image.save(cell, os.path.join(pose_dir, single_name))
            grid.blit(cell, (20 + idx * 215, 24))

        if tag == "male":
            pygame.image.save(grid, grid_path)

    ref_bank = _get_referee_bank()
    if ref_bank is not None and ref_bank.poses:
        for idx, surf in enumerate(ref_bank.poses):
            cell = pygame.Surface((200, 240), pygame.SRCALPHA)
            cell.fill((34, 38, 56, 255))
            pygame.draw.rect(cell, PALETTE["hud_border"], (0, 0, 200, 240), 2)
            cell.blit(surf, (100 - surf.get_width() // 2, 195 - surf.get_height()))
            cell.blit(f_lbl.render(f"REF #{idx}", True, PALETTE["text_gold"]), (10, 8))
            pygame.image.save(cell, os.path.join(pose_dir, f"referee_{idx:02d}.png"))


def _generate_screenshots(shot_dir: str) -> None:
    renderer = ArcadeRenderer()
    o0 = FIGHTER_OUTFITS[0]  # Dragon Yellow
    o1 = FIGHTER_OUTFITS[1]  # Classic White Gi
    o2 = FIGHTER_OUTFITS[2]  # Adriatic Blue Gi
    o3 = FIGHTER_OUTFITS[3]  # Shadow Black
    o4 = FIGHTER_OUTFITS[4]  # Crimson Montenegro

    p1 = Fighter(
        name="LEE (P1)",
        x=435.0,
        facing=1,
        suit_color=o0["suit"],
        shade_color=o0["shade"],
        highlight_color=o0["highlight"],
        stripe_color=o0["stripe"],
        belt_color=o0["belt"],
    )
    p2 = Fighter(
        name="MILENA (ZETA)",
        x=845.0,
        facing=-1,
        suit_color=o2["suit"],
        shade_color=o2["shade"],
        highlight_color=o2["highlight"],
        stripe_color=o2["stripe"],
        belt_color=o2["belt"],
        is_ai=True,
    )

    # 1. Jadran Coast: LEE (M, Yellow) vs MILENA (F, Adriatic Blue)
    p1.apply_profile(name="LEE (P1)", gender="M", hair_style="black", body_scale=1.0, outfit=o0)
    p2.apply_profile(name="MILENA (ZETA)", gender="F", hair_style="chestnut", body_scale=0.96, outfit=o2)
    p1.score = 1.0
    p2.score = 0.5
    renderer.set_stage(0)
    s1 = pygame.Surface((BASE_WIDTH, BASE_HEIGHT))
    renderer.render_fight(s1, p1, p2, 54.0, 1.2, "1P - WHITE BELT", "SFX + MUSIC")
    pygame.image.save(s1, os.path.join(shot_dir, "screen_jadran_duel.png"))

    # 2. Durmitor Tour: JELENA (F, Crimson) vs VUK (M, Shadow Black)
    p1.apply_profile(name="JELENA (P1)", gender="F", hair_style="chestnut", body_scale=0.96, outfit=o4)
    p2.apply_profile(name="VUK (DURMITOR)", gender="M", hair_style="silver", body_scale=1.03, outfit=o3)
    p1.score = 2.0
    p2.score = 1.0
    renderer.set_stage(2)
    s2 = pygame.Surface((BASE_WIDTH, BASE_HEIGHT))
    renderer.render_fight(
        s2, p1, p2, 48.0, 2.4, "C1 - 3/8", "SFX + MUSIC",
        belt_name="WHITE BELT", run_points=2650, best_points=4200,
    )
    pygame.image.save(s2, os.path.join(shot_dir, "screen_durmitor_tour.png"))

    # 3. City Kvart 2P Local Duel: JELENA (F, Classic White) vs MARKO (M, Adriatic Blue)
    p1.apply_profile(name="JELENA (P1)", gender="F", hair_style="black", body_scale=0.96, outfit=o1)
    p2.apply_profile(name="MARKO (P2)", gender="M", hair_style="auburn", body_scale=1.0, outfit=o2)
    p2.is_ai = False
    p1.score = 1.5
    p2.score = 1.5
    renderer.set_stage(3)
    s3 = pygame.Surface((BASE_WIDTH, BASE_HEIGHT))
    renderer.render_fight(s3, p1, p2, 50.0, 3.6, "2P LOCAL DUEL", "SFX + MUSIC")
    pygame.image.save(s3, os.path.join(shot_dir, "screen_citi_kvart_local.png"))


def main() -> None:
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
    pygame.init()
    try:
        preload_sprites()
        bake_bundled_sprite_cache()
        diag_dir, shot_dir, pose_dir = _ensure_dirs()
        _generate_icon()
        _generate_diagrams(diag_dir)
        _generate_sliced_previews(pose_dir)
        _generate_screenshots(shot_dir)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
