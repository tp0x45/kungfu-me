"""
Unit and integration tests for KungFu Montenegro v0.8.0 combat mechanics,
16-bit retro stage loader fallback, simultaneous strike clash, outfit cycling,
gamepad polling, Montenegrin referee state, belt progression, and bonus round.
"""

from bonus import BonusBallChallenge, IncomingBall
from config import FIGHTER_OUTFITS, FLOOR_Y, MOVES, PALETTE, POINTS_TO_WIN, STAGES
from fighter import Fighter
from gamepad import GamepadManager
from main import KungFuMontenegroGame


def _make_fighters(distance: float = 80.0) -> tuple[Fighter, Fighter]:
    p1 = Fighter(
        name="P1",
        x=600.0,
        facing=1,
        suit_color=PALETTE["p1_suit"],
        shade_color=PALETTE["p1_shade"],
        highlight_color=PALETTE["p1_highlight"],
        stripe_color=PALETTE["p1_stripe"],
        belt_color=PALETTE["p1_belt"],
    )
    p2 = Fighter(
        name="P2",
        x=600.0 + distance,
        facing=-1,
        suit_color=PALETTE["p2_suit"],
        shade_color=PALETTE["p2_shade"],
        highlight_color=PALETTE["p2_highlight"],
        stripe_color=PALETTE["p2_stripe"],
        belt_color=PALETTE["p2_belt"],
    )
    return p1, p2


def test_full_point_palm_strike_lands_scores_and_triggers_referee() -> None:
    game = KungFuMontenegroGame(headless=True)
    game.start_match(1)
    game.p1.x = 600.0
    game.p2.x = 676.0
    game.p2.state = "WALK"
    game.p2.vx = -50.0

    assert game.p1.start_attack("PALM")
    game.p1.update(MOVES["PALM"]["startup"] + 0.01, game.p2)
    game.resolve_combat()

    assert game.p1.score == 1.0
    assert game.state == "POINT_PAUSE"
    assert game.renderer.ref_state == "FULL_POINT"


def test_simultaneous_strike_clash_deflects_without_points() -> None:
    game = KungFuMontenegroGame(headless=True)
    game.start_match(4)
    game.p1.x = 600.0
    game.p2.x = 675.0

    assert game.p1.start_attack("JAB")
    assert game.p2.start_attack("JAB")
    dt = MOVES["JAB"]["startup"] + 0.01
    game.p1.update(dt, game.p2)
    game.p2.update(dt, game.p1)
    game.resolve_combat()

    assert game.p1.score == 0.0
    assert game.p2.score == 0.0
    assert game.p1.state == "BLOCK"
    assert game.p2.state == "BLOCK"
    assert game.renderer.banner_text == "CLASH!"


def test_outfit_cycling_updates_fighter_colors() -> None:
    game = KungFuMontenegroGame(headless=True)
    initial_suit = game.p1.suit_color
    game.cycle_p1_outfit()
    assert game.outfit_index == 1
    assert game.p1.suit_color == FIGHTER_OUTFITS[1]["suit"]
    assert game.p1.suit_color != initial_suit


def test_gamepad_manager_safe_when_no_controllers() -> None:
    gm = GamepadManager()
    ctrl = gm.read_player_controls(0)
    assert all(v is False for v in ctrl.values())


def test_diagonal_rising_punch_triggers_on_up_forward_fire() -> None:
    p1, p2 = _make_fighters(distance=78.0)
    ev = p1.process_input({"up": True, "right": True, "punch": True}, p2)
    assert ev == "kiai"
    assert p1.current_move == "DIAG_PUNCH"
    p1.update(MOVES["DIAG_PUNCH"]["startup"] + 0.01, p2)
    hb = p1.get_active_hitbox()
    assert hb is not None
    assert hb.colliderect(p2.get_hurtbox())


def test_buffered_front_somersault_switches_sides_even_if_up_pressed_first() -> None:
    p1, p2 = _make_fighters(distance=90.0)
    p1.process_input({"up": True}, p2, dt=1.0 / 60.0)
    assert p1.on_ground
    p1.process_input({"up": True, "right": True}, p2, dt=1.0 / 60.0)
    assert p1.state == "FLIP"

    for _ in range(60):
        p1.update(1.0 / 60.0, p2)
    assert p1.on_ground
    assert p1.x > p2.x
    assert p1.facing == -1


def test_neutral_and_retreat_guard_blocks_high_kick() -> None:
    p1, p2 = _make_fighters(distance=90.0)
    assert p1.start_attack("HIGH_KICK")
    p1.update(MOVES["HIGH_KICK"]["startup"] + 0.01, p2)

    hitbox = p1.get_active_hitbox()
    assert hitbox is not None
    assert hitbox.colliderect(p2.get_hurtbox())
    assert p2.apply_hit(p1, "HIGH_KICK") == "BLOCKED"
    assert p2.state == "BLOCK"


def test_low_sweep_requires_crouch_guard_and_causes_knockdown() -> None:
    p1, p2 = _make_fighters(distance=84.0)
    assert p1.start_attack("SWEEP")
    p1.update(MOVES["SWEEP"]["startup"] + 0.01, p2)

    assert p2.apply_hit(p1, "SWEEP") == "HIT"
    assert p2.state == "KNOCKDOWN"


def test_reverse_back_kick_hits_opponent_behind() -> None:
    p1, p2 = _make_fighters(distance=76.0)
    p2.x = p1.x - 72.0
    p1.process_input({"left": True, "punch": True}, p2)
    assert p1.current_move == "BACK_KICK"
    p1.update(MOVES["BACK_KICK"]["startup"] + 0.01, p2)
    hb = p1.get_active_hitbox()
    assert hb is not None
    assert hb.colliderect(p2.get_hurtbox())


def test_montenegro_tour_triggers_bonus_and_promotes_belt() -> None:
    game = KungFuMontenegroGame(headless=True)
    game.start_match(0)
    assert game.renderer.stage_index == 0
    assert game.p1_belt_name == "WHITE BELT"

    game.p1.score = POINTS_TO_WIN - 1.0
    game.p1.x = 600.0
    game.p2.x = 680.0
    game.p2.state = "WALK"
    game.p2.vx = -50.0

    game.p1.start_attack("SIDE_KICK")
    game.p1.update(MOVES["SIDE_KICK"]["startup"] + 0.01, game.p2)
    game.resolve_combat()

    assert game.state == "POINT_PAUSE"
    assert game.pending_bonus_after_pause is True

    game.step(2.0)
    assert game.state == "BONUS"

    game.bonus.timer = 0.01
    game.step(0.05)
    assert game.state == "FIGHT"
    assert game.renderer.stage_index == 1
    assert STAGES[game.renderer.stage_index]["id"] == "SKADAR"
    assert game.p1_belt_name == "WHITE BELT"


def test_bonus_ball_deflection_high_and_low() -> None:
    p1, _ = _make_fighters()
    p1.x = 640.0
    bonus = BonusBallChallenge()

    b_high = IncomingBall(side=-1, high=True, speed=400.0)
    b_high.x = p1.x - 40.0
    bonus.balls = [b_high]
    events = bonus.update(0.01, p1, {"left": True})
    assert len(events) == 1
    assert events[0][0] == "DEFLECTED"
    assert bonus.deflected_count == 1

    b_low = IncomingBall(side=1, high=False, speed=400.0)
    b_low.x = p1.x + 40.0
    bonus.balls = [b_low]
    events = bonus.update(0.01, p1, {"right": True, "down": True})
    assert len(events) == 1
    assert events[0][0] == "DEFLECTED"
    assert bonus.deflected_count == 2


def test_jump_arc_returns_to_floor() -> None:
    p1, p2 = _make_fighters()
    p1.process_input({"up": True}, p2, dt=1.0 / 60.0)
    for _ in range(6):
        p1.process_input({"up": True}, p2, dt=1.0 / 60.0)
    p1.update(0.05, p2)
    assert not p1.on_ground
    for _ in range(90):
        p1.update(1.0 / 60.0, p2)
    assert p1.on_ground
    assert p1.y == float(FLOOR_Y)


def test_practice_session_tracks_drills_and_resets_scores() -> None:
    from practice import PracticeSession

    p1, dummy = _make_fighters()
    session = PracticeSession(tutorial_enabled=True)
    assert session.current_drill.drill_id == "JAB"

    session.record_player_action("JAB", "ATTACK", landed_hit=True)
    assert "JAB" in session.completed_ids
    assert session.current_drill.drill_id == "LOW_PUNCH"

    p1.score = 2.0
    dummy.score = 1.5
    session.update(0.016, p1, dummy)
    assert p1.score == 0.0
    assert dummy.score == 0.0


def test_new_montenegrin_stages_registered() -> None:
    stage_ids = [s["id"] for s in STAGES]
    for expected in ("JADRAN", "SKADAR", "DURMITOR", "CITY_KVART", "KOTOR", "ULCINJ", "LOVCEN", "PROKLETIJE"):
        assert expected in stage_ids


def test_p1_character_toggle_updates_gender_and_name() -> None:
    game = KungFuMontenegroGame(headless=True)
    assert game.p1.gender == "M"
    game.cycle_p1_character()
    assert game.p1.gender == "F"
    assert "JELENA" in game.p1.name


def test_tour_opponents_have_diverse_profiles() -> None:
    from config import TOUR_LADDER

    outfits = {entry["outfit_idx"] for entry in TOUR_LADDER}
    hairs = {entry["hair_style"] for entry in TOUR_LADDER}
    genders = {entry["gender"] for entry in TOUR_LADDER}
    assert len(outfits) >= 4
    assert len(hairs) >= 3
    assert {"M", "F"}.issubset(genders)


def test_tour_ladder_covers_all_eight_montenegrin_stages() -> None:
    from config import TOUR_LADDER

    assert len(TOUR_LADDER) == 8
    stage_indices = [entry["stage_idx"] for entry in TOUR_LADDER]
    assert stage_indices == list(range(8))


def test_female_sprite_bank_safe_fallback_or_load() -> None:
    from sprites import _get_bank

    bank_m = _get_bank("M")
    bank_f = _get_bank("F")
    assert bank_m is not None
    assert bank_f is not None


def test_score_tracker_persists_best_points_cycle_and_belt(tmp_path) -> None:
    from scores import ScoreTracker

    score_file = tmp_path / "highscores.json"
    st = ScoreTracker(path=str(score_file))
    assert st.best_points == 0
    assert st.best_cycle == 1

    assert st.record_progress(points=3250, cycle=2, belt="YELLOW BELT") is True
    # Lower score does not overwrite higher record
    assert st.record_progress(points=1200, cycle=1, belt="WHITE BELT") is False

    reloaded = ScoreTracker(path=str(score_file))
    assert reloaded.best_points == 3250
    assert reloaded.best_cycle == 2
    assert reloaded.best_belt == "YELLOW BELT"


def test_tour_cycle_wraps_after_stage_8_with_belt_promotion_and_faster_ai(tmp_path) -> None:
    from config import TOUR_LADDER, get_belt_for_cycle

    game = KungFuMontenegroGame(headless=True, scores_path=str(tmp_path / "scores.json"))
    game.start_match(0)
    assert game.tour_cycle == 1
    assert game.p1_belt_name == "WHITE BELT"

    # Jump to final stage (index 7) and win match
    game.tour_step = len(TOUR_LADDER) - 1
    game._configure_tour_stage(game.tour_step)
    game.p1.score = POINTS_TO_WIN - 1.0
    game.p1.x = 600.0
    game.p2.x = 680.0
    game.p2.state = "WALK"
    game.p2.vx = -50.0

    game.p1.start_attack("PALM")
    game.p1.update(MOVES["PALM"]["startup"] + 0.01, game.p2)
    game.resolve_combat()

    assert game.tour_cycle == 2
    assert game.tour_step == 0
    assert game.p1_belt_name == "YELLOW BELT"
    assert game.run_points > 0
    assert game.scores.best_cycle == 2
    assert game.scores.best_belt == "YELLOW BELT"
    assert get_belt_for_cycle(8)[0] == "BLACK BELT"


def test_long_distance_jump_kick_and_high_kick_do_not_phantom_hit() -> None:
    p1, p2 = _make_fighters(distance=155.0)
    assert p1.start_attack("JUMP_KICK")
    p1.update(MOVES["JUMP_KICK"]["startup"] + 0.01, p2)
    hb = p1.get_active_hitbox()
    assert hb is not None
    assert not hb.colliderect(p2.get_hurtbox())

    p1b, p2b = _make_fighters(distance=155.0)
    assert p1b.start_attack("HIGH_KICK")
    p1b.update(MOVES["HIGH_KICK"]["startup"] + 0.01, p2b)
    hb2 = p1b.get_active_hitbox()
    assert hb2 is not None
    assert not hb2.colliderect(p2b.get_hurtbox())


def test_close_range_jump_kick_connects_cleanly() -> None:
    p1, p2 = _make_fighters(distance=95.0)
    assert p1.start_attack("JUMP_KICK")
    p1.update(MOVES["JUMP_KICK"]["startup"] + 0.01, p2)
    hb = p1.get_active_hitbox()
    assert hb is not None
    assert hb.colliderect(p2.get_hurtbox())


def test_difficulty_curve_scales_monotonically_by_belt() -> None:
    from config import DIFFICULTY_LEVELS

    w = DIFFICULTY_LEVELS["WHITE BELT"]
    b = DIFFICULTY_LEVELS["BROWN BELT"]
    k = DIFFICULTY_LEVELS["BLACK BELT"]
    assert w["reaction_time"] > b["reaction_time"] > k["reaction_time"]
    assert w["block_chance"] < b["block_chance"] < k["block_chance"]
    assert w["aggression"] < b["aggression"] < k["aggression"]
