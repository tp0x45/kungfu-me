"""
Unit and integration tests for KungFu Montenegro combat mechanics, hitboxes,
somersault side-switching, reverse kicks, blocking, and tour progression.
"""

from config import FLOOR_Y, MOVES, PALETTE, POINTS_TO_WIN, STAGES
from fighter import Fighter
from main import KungFuMontenegroGame


def _make_fighters(distance: float = 40.0) -> tuple[Fighter, Fighter]:
    p1 = Fighter(
        name="P1",
        x=300.0,
        facing=1,
        suit_color=PALETTE["p1_suit"],
        shade_color=PALETTE["p1_shade"],
        stripe_color=PALETTE["p1_stripe"],
        belt_color=PALETTE["p1_belt"],
    )
    p2 = Fighter(
        name="P2",
        x=300.0 + distance,
        facing=-1,
        suit_color=PALETTE["p2_suit"],
        shade_color=PALETTE["p2_shade"],
        stripe_color=PALETTE["p2_stripe"],
        belt_color=PALETTE["p2_belt"],
    )
    return p1, p2


def test_full_point_palm_strike_lands_and_scores() -> None:
    game = KungFuMontenegroGame(headless=True)
    game.start_match(1)
    game.p1.x = 300.0
    game.p2.x = 338.0

    assert game.p1.start_attack("PALM")
    game.p1.update(MOVES["PALM"]["startup"] + 0.01, game.p2)
    game.resolve_combat()

    assert game.p1.score == 1.0
    assert game.state == "POINT_PAUSE"


def test_neutral_and_retreat_guard_blocks_high_kick() -> None:
    p1, p2 = _make_fighters(distance=45.0)
    assert p1.start_attack("HIGH_KICK")
    p1.update(MOVES["HIGH_KICK"]["startup"] + 0.01, p2)

    hitbox = p1.get_active_hitbox()
    assert hitbox is not None
    assert hitbox.colliderect(p2.get_hurtbox())
    assert p2.apply_hit(p1, "HIGH_KICK") == "BLOCKED"
    assert p2.state == "BLOCK"


def test_low_sweep_requires_crouch_guard_and_causes_knockdown() -> None:
    p1, p2 = _make_fighters(distance=42.0)
    assert p1.start_attack("SWEEP")
    p1.update(MOVES["SWEEP"]["startup"] + 0.01, p2)

    assert p2.apply_hit(p1, "SWEEP") == "HIT"
    assert p2.state == "KNOCKDOWN"


def test_crouch_blocks_low_sweep() -> None:
    p1, p2 = _make_fighters(distance=42.0)
    p2.state = "CROUCH"
    assert p2.apply_hit(p1, "SWEEP") == "BLOCKED"


def test_front_somersault_switches_sides_and_turns_fighter() -> None:
    p1, p2 = _make_fighters(distance=45.0)
    p1.process_input({"up": True, "right": True}, p2)
    assert p1.state == "FLIP"
    for _ in range(60):
        p1.update(1.0 / 60.0, p2)
    assert p1.on_ground
    assert p1.x > p2.x
    assert p1.facing == -1


def test_reverse_back_kick_hits_opponent_behind() -> None:
    p1, p2 = _make_fighters(distance=38.0)
    p2.x = p1.x - 36.0
    p1.process_input({"left": True, "punch": True}, p2)
    assert p1.current_move == "BACK_KICK"
    p1.update(MOVES["BACK_KICK"]["startup"] + 0.01, p2)
    hb = p1.get_active_hitbox()
    assert hb is not None
    assert hb.colliderect(p2.get_hurtbox())


def test_montenegro_tour_advances_stages_on_win() -> None:
    game = KungFuMontenegroGame(headless=True)
    game.start_match(0)
    assert game.renderer.stage_index == 0

    game.p1.score = POINTS_TO_WIN - 1.0
    game.p1.x = 300.0
    game.p2.x = 340.0
    game.p1.start_attack("SIDE_KICK")
    game.p1.update(MOVES["SIDE_KICK"]["startup"] + 0.01, game.p2)
    game.resolve_combat()

    assert game.state == "POINT_PAUSE"
    assert game.tour_step == 1

    game.step(2.0)
    assert game.state == "FIGHT"
    assert game.renderer.stage_index == 1
    assert STAGES[game.renderer.stage_index]["id"] == "SKADAR"


def test_jump_arc_returns_to_floor() -> None:
    p1, p2 = _make_fighters()
    p1.process_input({"up": True}, p2)
    p1.update(0.05, p2)
    assert not p1.on_ground
    for _ in range(90):
        p1.update(1.0 / 60.0, p2)
    assert p1.on_ground
    assert p1.y == float(FLOOR_Y)
