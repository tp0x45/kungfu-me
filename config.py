"""
Configuration, constants, palettes, Montenegrin stages, and IK-style move definitions
for KungFu Montenegro (kungfu-me).
"""

REPO_NAME = "kungfu-me"
GAME_TITLE = "KUNGFU MONTENEGRO"
GAME_SUBTITLE = "16-BIT ARCADE MARTIAL ARTS DUEL"
VERSION = "0.3.0"

# Base internal 16:9 arcade resolution (scaled cleanly to window)
BASE_WIDTH = 640
BASE_HEIGHT = 360
FPS = 60

WINDOW_RESOLUTIONS = [
    (960, 540),
    (1280, 720),
    (1600, 900),
    (1920, 1080),
]

# Arena geometry
FLOOR_Y = 292
ARENA_LEFT = 54
ARENA_RIGHT = BASE_WIDTH - 54
GRAVITY = 1360.0
JUMP_VELOCITY = -465.0
FLIP_VELOCITY = -495.0
WALK_SPEED = 158.0
RETREAT_SPEED = 134.0
FLIP_SPEED = 235.0

# Match rules
POINTS_TO_WIN = 3.0
ROUND_TIME_SECONDS = 60.0

# Audio modes
AUDIO_MODES = ["SFX + MUSIC", "SFX ONLY", "MUTED"]

# Four iconic Montenegrin arenas
STAGES = [
    {
        "id": "JADRAN",
        "name": "JADRAN COAST - SVETI STEFAN & BAR",
        "short_name": "JADRAN COAST",
        "sky_top": (18, 16, 46),
        "sky_mid": (92, 36, 74),
        "sky_low": (218, 96, 54),
        "floor_base": (48, 32, 26),
        "floor_trim": (86, 58, 44),
        "reflection_alpha": 54,
    },
    {
        "id": "SKADAR",
        "name": "SKADAR LAKE - VIRPAZAR & VRANJINA",
        "short_name": "SKADAR LAKE",
        "sky_top": (22, 48, 72),
        "sky_mid": (58, 106, 122),
        "sky_low": (162, 198, 178),
        "floor_base": (58, 62, 66),
        "floor_trim": (98, 104, 110),
        "reflection_alpha": 46,
    },
    {
        "id": "DURMITOR",
        "name": "DURMITOR - CRNO JEZERO & BOBOTOV KUK",
        "short_name": "DURMITOR",
        "sky_top": (14, 22, 48),
        "sky_mid": (38, 62, 104),
        "sky_low": (118, 146, 184),
        "floor_base": (44, 48, 54),
        "floor_trim": (82, 92, 98),
        "reflection_alpha": 38,
    },
    {
        "id": "CITY_KVART",
        "name": "PODGORICA - CITY KVART NIGHT",
        "short_name": "CITY KVART PG",
        "sky_top": (10, 10, 24),
        "sky_mid": (20, 18, 44),
        "sky_low": (38, 28, 68),
        "floor_base": (26, 28, 36),
        "floor_trim": (64, 72, 92),
        "reflection_alpha": 64,
    },
]

# AI Difficulty presets (belts)
DIFFICULTY_LEVELS = {
    "WHITE BELT": {
        "reaction_time": 0.40,
        "block_chance": 0.25,
        "aggression": 0.48,
        "preferred_range": 62,
    },
    "BROWN BELT": {
        "reaction_time": 0.23,
        "block_chance": 0.56,
        "aggression": 0.70,
        "preferred_range": 56,
    },
    "BLACK BELT": {
        "reaction_time": 0.13,
        "block_chance": 0.82,
        "aggression": 0.86,
        "preferred_range": 52,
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
    "p1_suit": (244, 200, 24),      # Iconic yellow jumpsuit
    "p1_shade": (184, 138, 12),
    "p1_stripe": (20, 20, 26),
    "p1_belt": (20, 20, 26),
    "p2_suit": (236, 240, 248),     # Crisp white/red gi
    "p2_shade": (172, 182, 202),
    "p2_stripe": (204, 34, 44),
    "p2_belt": (204, 34, 44),
    "skin": (238, 188, 144),
    "skin_shade": (192, 140, 102),
    "hair": (24, 20, 22),
    "outline": (14, 12, 18),
}

MOVES = {
    "JAB": {
        "name": "Quick Jab",
        "startup": 0.06,
        "active": 0.09,
        "recovery": 0.13,
        "points": 0.5,
        "reach": 46,
        "height_offset": -58,
        "box_h": 18,
        "knockback": 75.0,
        "knockdown": False,
        "low": False,
        "reverse": False,
    },
    "PALM": {
        "name": "Dragon Palm",
        "startup": 0.10,
        "active": 0.11,
        "recovery": 0.18,
        "points": 1.0,
        "reach": 54,
        "height_offset": -54,
        "box_h": 22,
        "knockback": 145.0,
        "knockdown": False,
        "low": False,
        "reverse": False,
    },
    "LOW_PUNCH": {
        "name": "Crouch Punch",
        "startup": 0.07,
        "active": 0.10,
        "recovery": 0.15,
        "points": 0.5,
        "reach": 48,
        "height_offset": -32,
        "box_h": 18,
        "knockback": 85.0,
        "knockdown": False,
        "low": True,
        "reverse": False,
    },
    "SIDE_KICK": {
        "name": "Side Kick",
        "startup": 0.11,
        "active": 0.12,
        "recovery": 0.20,
        "points": 1.0,
        "reach": 64,
        "height_offset": -50,
        "box_h": 22,
        "knockback": 175.0,
        "knockdown": False,
        "low": False,
        "reverse": False,
    },
    "HIGH_KICK": {
        "name": "Roundhouse Head Kick",
        "startup": 0.13,
        "active": 0.12,
        "recovery": 0.23,
        "points": 1.0,
        "reach": 68,
        "height_offset": -70,
        "box_h": 22,
        "knockback": 210.0,
        "knockdown": True,
        "low": False,
        "reverse": False,
    },
    "SWEEP": {
        "name": "Low Foot Sweep",
        "startup": 0.11,
        "active": 0.12,
        "recovery": 0.22,
        "points": 1.0,
        "reach": 62,
        "height_offset": -18,
        "box_h": 18,
        "knockback": 135.0,
        "knockdown": True,
        "low": True,
        "reverse": False,
    },
    "BACK_KICK": {
        "name": "Reverse Back Kick",
        "startup": 0.10,
        "active": 0.13,
        "recovery": 0.20,
        "points": 1.0,
        "reach": 64,
        "height_offset": -52,
        "box_h": 24,
        "knockback": 185.0,
        "knockdown": True,
        "low": False,
        "reverse": True,
    },
    "JUMP_KICK": {
        "name": "Flying Kick",
        "startup": 0.06,
        "active": 0.24,
        "recovery": 0.16,
        "points": 1.0,
        "reach": 64,
        "height_offset": -38,
        "box_h": 26,
        "knockback": 195.0,
        "knockdown": True,
        "low": False,
        "reverse": False,
    },
}
