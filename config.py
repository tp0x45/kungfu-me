"""
Configuration, constants, palettes, Montenegrin stages, and IK-style move definitions
for KungFu Montenegro (kungfu-me) v0.4.0 (Native 1280x720 HD).
"""

REPO_NAME = "kungfu-me"
GAME_TITLE = "KUNGFU MONTENEGRO"
GAME_SUBTITLE = "16-BIT HD ARCADE MARTIAL ARTS DUEL"
VERSION = "0.4.0"

# Native 1280x720 16:9 HD arcade resolution
BASE_WIDTH = 1280
BASE_HEIGHT = 720
FPS = 60

WINDOW_RESOLUTIONS = [
    (1280, 720),
    (1600, 900),
    (1920, 1080),
]

# Arena geometry (scaled to 1280x720)
FLOOR_Y = 590
ARENA_LEFT = 110
ARENA_RIGHT = BASE_WIDTH - 110
GRAVITY = 2650.0
JUMP_VELOCITY = -910.0
FLIP_VELOCITY = -960.0
WALK_SPEED = 315.0
RETREAT_SPEED = 265.0
FLIP_SPEED = 460.0

# Input buffer window (seconds) so Up + Left/Right diagonals trigger flips reliably
JUMP_BUFFER_WINDOW = 0.075

# Match rules
POINTS_TO_WIN = 3.0
ROUND_TIME_SECONDS = 60.0

# Audio modes
AUDIO_MODES = ["SFX + MUSIC", "SFX ONLY", "MUTED"]

# Four iconic Montenegrin arenas (1280x720 HD palettes)
STAGES = [
    {
        "id": "JADRAN",
        "name": "JADRAN COAST - SVETI STEFAN & BAR",
        "short_name": "JADRAN COAST",
        "sky_top": (18, 16, 48),
        "sky_mid": (96, 36, 76),
        "sky_low": (224, 98, 52),
        "floor_base": (52, 34, 26),
        "floor_trim": (94, 64, 48),
        "reflection_alpha": 58,
    },
    {
        "id": "SKADAR",
        "name": "SKADAR LAKE - VIRPAZAR & VRANJINA",
        "short_name": "SKADAR LAKE",
        "sky_top": (20, 48, 76),
        "sky_mid": (58, 110, 128),
        "sky_low": (166, 204, 182),
        "floor_base": (60, 64, 70),
        "floor_trim": (104, 112, 118),
        "reflection_alpha": 48,
    },
    {
        "id": "DURMITOR",
        "name": "DURMITOR - CRNO JEZERO & BOBOTOV KUK",
        "short_name": "DURMITOR",
        "sky_top": (14, 22, 50),
        "sky_mid": (38, 64, 108),
        "sky_low": (122, 152, 190),
        "floor_base": (46, 50, 58),
        "floor_trim": (86, 96, 104),
        "reflection_alpha": 40,
    },
    {
        "id": "CITY_KVART",
        "name": "PODGORICA - CITY KVART NIGHT",
        "short_name": "CITY KVART PG",
        "sky_top": (10, 10, 24),
        "sky_mid": (20, 18, 44),
        "sky_low": (38, 28, 68),
        "floor_base": (26, 28, 36),
        "floor_trim": (66, 76, 98),
        "reflection_alpha": 68,
    },
]

# AI Difficulty presets (belts)
DIFFICULTY_LEVELS = {
    "WHITE BELT": {
        "reaction_time": 0.40,
        "block_chance": 0.25,
        "aggression": 0.48,
        "preferred_range": 124,
    },
    "BROWN BELT": {
        "reaction_time": 0.23,
        "block_chance": 0.56,
        "aggression": 0.70,
        "preferred_range": 112,
    },
    "BLACK BELT": {
        "reaction_time": 0.13,
        "block_chance": 0.82,
        "aggression": 0.86,
        "preferred_range": 104,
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
    "p1_shade": (176, 130, 10),
    "p1_highlight": (255, 234, 110),
    "p1_stripe": (20, 20, 26),
    "p1_belt": (20, 20, 26),
    "p2_suit": (236, 240, 248),     # Crisp white/red gi
    "p2_shade": (164, 174, 196),
    "p2_highlight": (255, 255, 255),
    "p2_stripe": (204, 34, 44),
    "p2_belt": (204, 34, 44),
    "skin": (238, 188, 144),
    "skin_shade": (188, 136, 98),
    "hair": (24, 20, 22),
    "outline": (14, 12, 18),
}

# HD Move Table (dimensions calibrated to 1280x720)
MOVES = {
    "JAB": {
        "name": "Quick Jab",
        "startup": 0.06,
        "active": 0.10,
        "recovery": 0.14,
        "points": 0.5,
        "reach": 92,
        "height_offset": -118,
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
        "reach": 108,
        "height_offset": -110,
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
        "reach": 104,
        "height_offset": -146,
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
        "reach": 96,
        "height_offset": -68,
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
        "reach": 128,
        "height_offset": -102,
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
        "reach": 134,
        "height_offset": -142,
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
        "reach": 124,
        "height_offset": -38,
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
        "reach": 128,
        "height_offset": -106,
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
        "reach": 128,
        "height_offset": -82,
        "box_h": 48,
        "knockback": 390.0,
        "knockdown": True,
        "low": False,
        "reverse": False,
    },
}
