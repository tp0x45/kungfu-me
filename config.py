"""
Configuration, constants, resource path resolver, palettes, fighter outfits,
selectable characters, diverse opponent profiles, 8 Montenegrin stages,
cycle belt progression, and IK-style move definitions (v1.1.0).
"""

import os
import sys

REPO_NAME = "kungfu-me"
GAME_TITLE = "KUNGFU MONTENEGRO"
GAME_SUBTITLE = "16-BIT NEO-GEO ARCADE MARTIAL ARTS DUEL"
VERSION = "1.1.0"


def resource_path(relative_path: str) -> str:
    """Resolve asset paths for both source execution and PyInstaller bundles."""
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, relative_path)


BASE_WIDTH = 1280
BASE_HEIGHT = 720
FPS = 60

WINDOW_RESOLUTIONS = [
    (1280, 720),
    (1600, 900),
    (1920, 1080),
]

FLOOR_Y = 626
ARENA_LEFT = 115
ARENA_RIGHT = BASE_WIDTH - 115
GRAVITY = 2650.0
JUMP_VELOCITY = -920.0
FLIP_VELOCITY = -970.0
WALK_SPEED = 320.0
RETREAT_SPEED = 270.0
FLIP_SPEED = 470.0

JUMP_BUFFER_WINDOW = 0.075

POINTS_TO_WIN = 3.0
ROUND_TIME_SECONDS = 60.0
BONUS_ROUND_SECONDS = 25.0

AUDIO_MODES = ["SFX + MUSIC", "SFX ONLY", "MUTED"]

PLAYER_CHARACTERS = [
    {
        "name": "LEE (P1)",
        "label": "LEE [M]",
        "gender": "M",
        "hair_style": "black",
        "body_scale": 1.0,
    },
    {
        "name": "JELENA (P1)",
        "label": "JELENA [F]",
        "gender": "F",
        "hair_style": "chestnut",
        "body_scale": 0.96,
    },
]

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
    {
        "name": "CRIMSON MONTENEGRO",
        "suit": (184, 38, 46),
        "shade": (114, 22, 28),
        "highlight": (240, 102, 108),
        "stripe": (244, 200, 24),
        "belt": (244, 200, 24),
    },
]

# Belt progression awarded per 8-stage Tour cycle
BELT_RANKS = [
    ("WHITE BELT", (236, 240, 246)),
    ("YELLOW BELT", (244, 204, 36)),
    ("GREEN BELT", (42, 168, 78)),
    ("BLUE BELT", (44, 112, 214)),
    ("PURPLE BELT", (138, 66, 196)),
    ("BROWN BELT", (134, 78, 38)),
    ("RED BELT", (204, 34, 44)),
    ("BLACK BELT", (20, 20, 26)),
    ("GRANDMASTER", (255, 212, 71)),
]


def get_belt_for_cycle(cycle: int) -> tuple[str, tuple[int, int, int]]:
    """Return belt rank label and RGB color for 1-indexed tour cycle."""
    idx = max(0, cycle - 1)
    if idx < len(BELT_RANKS):
        return BELT_RANKS[idx]
    dan = idx - len(BELT_RANKS) + 2
    return (f"BLACK BELT DAN {dan}", (255, 212, 71))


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
    {
        "id": "KOTOR",
        "asset_stem": "stage_5_kotor",
        "name": "BOKA KOTORSKA - KOTOR BAY & WALLS",
        "short_name": "KOTOR BAY",
        "sky_top": (14, 34, 68),
        "sky_mid": (46, 86, 134),
        "sky_low": (184, 198, 214),
        "floor_base": (68, 66, 62),
        "floor_trim": (128, 122, 112),
        "reflection_alpha": 44,
    },
    {
        "id": "ULCINJ",
        "asset_stem": "stage_6_ulcinj",
        "name": "ULCINJ - OLD TOWN & ADA BOJANA",
        "short_name": "ULCINJ COAST",
        "sky_top": (24, 38, 86),
        "sky_mid": (128, 78, 92),
        "sky_low": (244, 162, 88),
        "floor_base": (88, 68, 46),
        "floor_trim": (154, 122, 82),
        "reflection_alpha": 40,
    },
    {
        "id": "LOVCEN",
        "asset_stem": "stage_7_lovcen",
        "name": "LOVCEN & CETINJE - KARST RIDGE",
        "short_name": "LOVCEN / CETINJE",
        "sky_top": (18, 26, 54),
        "sky_mid": (68, 82, 118),
        "sky_low": (182, 174, 168),
        "floor_base": (72, 74, 78),
        "floor_trim": (132, 134, 138),
        "reflection_alpha": 34,
    },
    {
        "id": "PROKLETIJE",
        "asset_stem": "stage_8_prokletije",
        "name": "PROKLETIJE & KOMOVI - ALPINE PEAKS",
        "short_name": "PROKLETIJE",
        "sky_top": (10, 18, 44),
        "sky_mid": (32, 58, 96),
        "sky_low": (138, 176, 206),
        "floor_base": (42, 54, 48),
        "floor_trim": (84, 108, 92),
        "reflection_alpha": 36,
    },
]

DIFFICULTY_LEVELS = {
    "WHITE BELT": {"reaction_time": 0.40, "block_chance": 0.25, "aggression": 0.48, "preferred_range": 128},
    "BROWN BELT": {"reaction_time": 0.23, "block_chance": 0.56, "aggression": 0.70, "preferred_range": 116},
    "BLACK BELT": {"reaction_time": 0.13, "block_chance": 0.82, "aggression": 0.86, "preferred_range": 108},
}

TOUR_LADDER = [
    {
        "stage_idx": 0,
        "belt": "WHITE BELT",
        "cpu_name": "BOJAN (BAR)",
        "gender": "M",
        "hair_style": "auburn",
        "body_scale": 1.0,
        "outfit_idx": 1,
        "ai_style": {"aggression_mult": 0.95, "block_mult": 0.95, "range_delta": 6},
    },
    {
        "stage_idx": 1,
        "belt": "WHITE BELT",
        "cpu_name": "MILENA (ZETA)",
        "gender": "F",
        "hair_style": "chestnut",
        "body_scale": 0.96,
        "outfit_idx": 2,
        "ai_style": {"aggression_mult": 1.02, "block_mult": 1.08, "range_delta": -2},
    },
    {
        "stage_idx": 2,
        "belt": "BROWN BELT",
        "cpu_name": "VUK (DURMITOR)",
        "gender": "M",
        "hair_style": "silver",
        "body_scale": 1.03,
        "outfit_idx": 3,
        "ai_style": {"aggression_mult": 1.08, "block_mult": 1.0, "range_delta": -6},
    },
    {
        "stage_idx": 3,
        "belt": "BROWN BELT",
        "cpu_name": "ANA (PODGORICA)",
        "gender": "F",
        "hair_style": "black",
        "body_scale": 0.96,
        "outfit_idx": 4,
        "ai_style": {"aggression_mult": 1.06, "block_mult": 1.12, "range_delta": -4},
    },
    {
        "stage_idx": 4,
        "belt": "BROWN BELT",
        "cpu_name": "LUKA (KOTOR)",
        "gender": "M",
        "hair_style": "auburn",
        "body_scale": 1.01,
        "outfit_idx": 2,
        "ai_style": {"aggression_mult": 1.04, "block_mult": 1.10, "range_delta": -2},
    },
    {
        "stage_idx": 5,
        "belt": "BLACK BELT",
        "cpu_name": "SARA (ULCINJ)",
        "gender": "F",
        "hair_style": "auburn",
        "body_scale": 0.96,
        "outfit_idx": 0,
        "ai_style": {"aggression_mult": 1.10, "block_mult": 1.06, "range_delta": -6},
    },
    {
        "stage_idx": 6,
        "belt": "BLACK BELT",
        "cpu_name": "PETAR (LOVCEN)",
        "gender": "M",
        "hair_style": "silver",
        "body_scale": 1.03,
        "outfit_idx": 1,
        "ai_style": {"aggression_mult": 1.08, "block_mult": 1.14, "range_delta": -4},
    },
    {
        "stage_idx": 7,
        "belt": "BLACK BELT",
        "cpu_name": "MASTER MARKO (PROKLETIJE)",
        "gender": "M",
        "hair_style": "black",
        "body_scale": 1.02,
        "outfit_idx": 4,
        "ai_style": {"aggression_mult": 1.12, "block_mult": 1.15, "range_delta": -6},
    },
]

SINGLE_DUEL_PROFILES = {
    "WHITE BELT": {
        "cpu_name": "BOJAN (WHITE)",
        "gender": "M",
        "hair_style": "auburn",
        "body_scale": 1.0,
        "outfit_idx": 1,
        "ai_style": {"aggression_mult": 1.0, "block_mult": 1.0, "range_delta": 0},
    },
    "BROWN BELT": {
        "cpu_name": "MILENA (BROWN)",
        "gender": "F",
        "hair_style": "chestnut",
        "body_scale": 0.96,
        "outfit_idx": 2,
        "ai_style": {"aggression_mult": 1.04, "block_mult": 1.08, "range_delta": -4},
    },
    "BLACK BELT": {
        "cpu_name": "VUK (BLACK)",
        "gender": "M",
        "hair_style": "silver",
        "body_scale": 1.02,
        "outfit_idx": 3,
        "ai_style": {"aggression_mult": 1.10, "block_mult": 1.05, "range_delta": -6},
    },
}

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
    "JAB": {"name": "Quick Jab", "startup": 0.06, "active": 0.10, "recovery": 0.14, "points": 0.5, "reach": 96, "height_offset": -132, "box_h": 34, "knockback": 150.0, "knockdown": False, "low": False, "reverse": False},
    "PALM": {"name": "Dragon Palm", "startup": 0.10, "active": 0.12, "recovery": 0.18, "points": 1.0, "reach": 114, "height_offset": -124, "box_h": 42, "knockback": 290.0, "knockdown": False, "low": False, "reverse": False},
    "DIAG_PUNCH": {"name": "Rising Diagonal Punch", "startup": 0.09, "active": 0.12, "recovery": 0.19, "points": 1.0, "reach": 110, "height_offset": -162, "box_h": 44, "knockback": 280.0, "knockdown": True, "low": False, "reverse": False},
    "LOW_PUNCH": {"name": "Low Lunge Punch", "startup": 0.07, "active": 0.11, "recovery": 0.16, "points": 0.5, "reach": 100, "height_offset": -76, "box_h": 34, "knockback": 170.0, "knockdown": False, "low": True, "reverse": False},
    "SIDE_KICK": {"name": "Side Kick", "startup": 0.11, "active": 0.13, "recovery": 0.21, "points": 1.0, "reach": 136, "height_offset": -114, "box_h": 42, "knockback": 350.0, "knockdown": False, "low": False, "reverse": False},
    "HIGH_KICK": {"name": "Roundhouse Head Kick", "startup": 0.13, "active": 0.13, "recovery": 0.24, "points": 1.0, "reach": 142, "height_offset": -158, "box_h": 44, "knockback": 420.0, "knockdown": True, "low": False, "reverse": False},
    "SWEEP": {"name": "Low Foot Sweep", "startup": 0.11, "active": 0.13, "recovery": 0.23, "points": 1.0, "reach": 130, "height_offset": -40, "box_h": 34, "knockback": 270.0, "knockdown": True, "low": True, "reverse": False},
    "BACK_KICK": {"name": "Reverse Back Kick", "startup": 0.10, "active": 0.14, "recovery": 0.21, "points": 1.0, "reach": 136, "height_offset": -118, "box_h": 46, "knockback": 370.0, "knockdown": True, "low": False, "reverse": True},
    "JUMP_KICK": {"name": "Flying Kick", "startup": 0.06, "active": 0.26, "recovery": 0.16, "points": 1.0, "reach": 136, "height_offset": -92, "box_h": 48, "knockback": 390.0, "knockdown": True, "low": False, "reverse": False},
}
