"""
Configuration, constants, resource path resolver, palettes, fighter outfits,
Montenegrin stages, belt progression, and IK-style move definitions (v0.8.0).
"""

import os
import sys

REPO_NAME = "kungfu-me"
GAME_TITLE = "KUNGFU MONTENEGRO"
GAME_SUBTITLE = "16-BIT NEO-GEO ARCADE MARTIAL ARTS DUEL"
VERSION = "0.8.0"


def resource_path(relative_path: str) -> str:
    """Resolve asset paths for both source execution and PyInstaller bundles."""
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, relative_path)


# Native 1280x720 16:9 HD arcade resolution
BASE_WIDTH = 1280
BASE_HEIGHT = 720
FPS = 60

WINDOW_RESOLUTIONS = [
    (1280, 720),
    (1600, 900),
    (1920, 1080),
]

# Arena geometry (1280x720 calibrated to foreground pier/path/street)
FLOOR_Y = 626
ARENA_LEFT = 115
ARENA_RIGHT = BASE_WIDTH - 115
GRAVITY = 2650.0
JUMP_VELOCITY = -920.0
FLIP_VELOCITY = -970.0
WALK_SPEED = 320.0
RETREAT_SPEED = 270.0
FLIP_SPEED = 470.0

# Input buffer window (seconds) so Up + Left/Right diagonals trigger flips reliably
JUMP_BUFFER_WINDOW = 0.075

# Match rules
POINTS_TO_WIN = 3.0
ROUND_TIME_SECONDS = 60.0
BONUS_ROUND_SECONDS = 25.0

# Audio modes
AUDIO_MODES = ["SFX + MUSIC", "SFX ONLY", "MUTED"]

# Selectable Fighter Outfits (Gi / Jumpsuit styles)
FIGHTER_OUTFITS = [
    {
        "name": "DRAGON YELLOW",
        "suit": (244, 200, 24),
        "shade": (168, 122, 8),
        "highlight": (255, 242, 140),
        "stripe": (20, 20, 26),
        "belt": (20, 20, 26),
    },
    {
        "name": "CLASSIC WHITE GI",
        "suit": (236, 240, 248),
        "shade": (156, 166, 190),
        "highlight": (255, 255, 255),
        "stripe": (204, 34, 44),
        "belt": (204, 34, 44),
    },
    {
        "name": "ADRIATIC BLUE GI",
        "suit": (42, 98, 184),
        "shade": (22, 54, 116),
        "highlight": (102, 164, 246),
        "stripe": (244, 200, 24),
        "belt": (244, 200, 24),
    },
    {
        "name": "SHADOW BLACK",
        "suit": (42, 44, 54),
        "shade": (20, 22, 28),
        "highlight": (90, 96, 118),
        "stripe": (214, 44, 52),
        "belt": (214, 44, 52),
    },
]

# Belt progression colors for Tour mode
BELT_RANKS = [
    ("WHITE BELT", (236, 240, 246)),
    ("GREEN BELT", (42, 168, 78)),
    ("BROWN BELT", (134, 78, 38)),
    ("BLACK BELT", (20, 20, 26)),
]

# Four iconic Montenegrin arenas (1280x720 HD + Neo-Geo artwork filenames)
STAGES = [
    {
        "id": "JADRAN",
        "asset_stem": "stage_1_jadran",
        "name": "JADRAN COAST - SVETI STEFAN & BAR",
        "short_name": "JADRAN COAST",
        "sky_top": (16, 14, 46),
        "sky_mid": (102, 36, 78),
        "sky_low": (232, 106, 52),
        "floor_base": (52, 34, 26),
        "floor_trim": (98, 66, 48),
        "reflection_alpha": 46,
    },
    {
        "id": "SKADAR",
        "asset_stem": "stage_2_skadar",
        "name": "SKADAR LAKE - VIRPAZAR & VRANJINA",
        "short_name": "SKADAR LAKE",
        "sky_top": (18, 46, 74),
        "sky_mid": (56, 114, 132),
        "sky_low": (172, 210, 186),
        "floor_base": (58, 62, 68),
        "floor_trim": (106, 114, 120),
        "reflection_alpha": 42,
    },
    {
        "id": "DURMITOR",
        "asset_stem": "stage_3_durmitor",
        "name": "DURMITOR - CRNO JEZERO & BOBOTOV KUK",
        "short_name": "DURMITOR",
        "sky_top": (12, 20, 48),
        "sky_mid": (36, 64, 112),
        "sky_low": (126, 158, 196),
        "floor_base": (44, 48, 56),
        "floor_trim": (88, 98, 106),
        "reflection_alpha": 38,
    },
    {
        "id": "CITY_KVART",
        "asset_stem": "stage_4_city_kvart",
        "name": "PODGORICA - CITY KVART NIGHT",
        "short_name": "CITY KVART PG",
        "sky_top": (10, 10, 24),
        "sky_mid": (20, 18, 44),
        "sky_low": (38, 28, 68),
        "floor_base": (26, 28, 36),
        "floor_trim": (68, 78, 102),
        "reflection_alpha": 58,
    },
]

# AI Difficulty presets (belts)
DIFFICULTY_LEVELS = {
    "WHITE BELT": {
        "reaction_time": 0.40,
        "block_chance": 0.25,
        "aggression": 0.48,
        "preferred_range": 128,
    },
    "BROWN BELT": {
        "reaction_time": 0.23,
        "block_chance": 0.56,
        "aggression": 0.70,
        "preferred_range": 116,
    },
    "BLACK BELT": {
        "reaction_time": 0.13,
        "block_chance": 0.82,
        "aggression": 0.86,
        "preferred_range": 108,
    },
}

# Montenegro Tour Ladder (progresses across all 4 stages)
TOUR_LADDER = [
    {"stage_idx": 0, "belt": "WHITE BELT", "cpu_name": "BOJAN (BAR)"},
    {"stage_idx": 1, "belt": "BROWN BELT", "cpu_name": "NIKOLA (ZETA)"},
    {"stage_idx": 2, "belt": "BLACK BELT", "cpu_name": "VUK (DURMITOR)"},
    {"stage_idx": 3, "belt": "BLACK BELT", "cpu_name": "MASTER MARKO (PG)"},
]

# Core UI & Fighter Palette
PALETTE = {
    "hud_bg": (12, 12, 24),
    "hud_border": (212, 175, 55),
    "text_light": (244, 242, 235),
    "text_gold": (255, 212, 71),
    "text_dim": (160, 168, 190),
    "p1_suit": (244, 200, 24),
    "p1_shade": (168, 122, 8),
    "p1_highlight": (255, 242, 140),
    "p1_stripe": (20, 20, 26),
    "p1_belt": (20, 20, 26),
    "p2_suit": (236, 240, 248),
    "p2_shade": (156, 166, 190),
    "p2_highlight": (255, 255, 255),
    "p2_stripe": (204, 34, 44),
    "p2_belt": (204, 34, 44),
    "skin": (236, 184, 140),
    "skin_shade": (178, 126, 88),
    "skin_hi": (252, 216, 180),
    "hair": (22, 18, 20),
    "outline": (14, 12, 18),
    "ref_vest": (188, 28, 36),
    "ref_gold": (238, 194, 58),
    "ref_shirt": (242, 242, 238),
    "ref_trousers": (28, 56, 112),
    "ref_sash": (214, 156, 38),
}

MOVES = {
    "JAB": {
        "name": "Quick Jab",
        "startup": 0.06,
        "active": 0.10,
        "recovery": 0.14,
        "points": 0.5,
        "reach": 96,
        "height_offset": -132,
        "box_h": 34,
        "knockback": 150.0,
        "knockdown": False,
        "low": False,
        "reverse": False,
    },
    "PALM": {
        "name": "Dragon Palm",
        "startup": 0.10,
        "active": 0.12,
        "recovery": 0.18,
        "points": 1.0,
        "reach": 114,
        "height_offset": -124,
        "box_h": 42,
        "knockback": 290.0,
        "knockdown": False,
        "low": False,
        "reverse": False,
    },
    "DIAG_PUNCH": {
        "name": "Rising Diagonal Punch",
        "startup": 0.09,
        "active": 0.12,
        "recovery": 0.19,
        "points": 1.0,
        "reach": 110,
        "height_offset": -162,
        "box_h": 44,
        "knockback": 280.0,
        "knockdown": True,
        "low": False,
        "reverse": False,
    },
    "LOW_PUNCH": {
        "name": "Low Lunge Punch",
        "startup": 0.07,
        "active": 0.11,
        "recovery": 0.16,
        "points": 0.5,
        "reach": 100,
        "height_offset": -76,
        "box_h": 34,
        "knockback": 170.0,
        "knockdown": False,
        "low": True,
        "reverse": False,
    },
    "SIDE_KICK": {
        "name": "Side Kick",
        "startup": 0.11,
        "active": 0.13,
        "recovery": 0.21,
        "points": 1.0,
        "reach": 136,
        "height_offset": -114,
        "box_h": 42,
        "knockback": 350.0,
        "knockdown": False,
        "low": False,
        "reverse": False,
    },
    "HIGH_KICK": {
        "name": "Roundhouse Head Kick",
        "startup": 0.13,
        "active": 0.13,
        "recovery": 0.24,
        "points": 1.0,
        "reach": 142,
        "height_offset": -158,
        "box_h": 44,
        "knockback": 420.0,
        "knockdown": True,
        "low": False,
        "reverse": False,
    },
    "SWEEP": {
        "name": "Low Foot Sweep",
        "startup": 0.11,
        "active": 0.13,
        "recovery": 0.23,
        "points": 1.0,
        "reach": 130,
        "height_offset": -40,
        "box_h": 34,
        "knockback": 270.0,
        "knockdown": True,
        "low": True,
        "reverse": False,
    },
    "BACK_KICK": {
        "name": "Reverse Back Kick",
        "startup": 0.10,
        "active": 0.14,
        "recovery": 0.21,
        "points": 1.0,
        "reach": 136,
        "height_offset": -118,
        "box_h": 46,
        "knockback": 370.0,
        "knockdown": True,
        "low": False,
        "reverse": True,
    },
    "JUMP_KICK": {
        "name": "Flying Kick",
        "startup": 0.06,
        "active": 0.26,
        "recovery": 0.16,
        "points": 1.0,
        "reach": 136,
        "height_offset": -92,
        "box_h": 48,
        "knockback": 390.0,
        "knockdown": True,
        "low": False,
        "reverse": False,
    },
}
