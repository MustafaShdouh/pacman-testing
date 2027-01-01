"""R12: a collision with a dangerous ghost costs one life."""
import pytest

from rules import (EAT_GHOST, LOSE_LIFE, NO_EFFECT,
                   ghost_collision_outcome)

# collided, is_super, ghost_dead, invincible, then the expected outcome.
EP_CASES = [
    pytest.param(True, False, False, False, LOSE_LIFE, id="R12-EP-01"),
    pytest.param(True, True, False, False, EAT_GHOST, id="R12-EP-02"),
    pytest.param(True, True, False, True, EAT_GHOST, id="R12-EP-03"),
    pytest.param(True, False, False, True, NO_EFFECT, id="R12-EP-04"),
    pytest.param(True, False, True, False, NO_EFFECT, id="R12-EP-05"),
    pytest.param(True, True, True, False, NO_EFFECT, id="R12-EP-06"),
    pytest.param(False, False, False, False, NO_EFFECT, id="R12-EP-07"),
    pytest.param(False, True, False, False, NO_EFFECT, id="R12-EP-08"),
]

SC_CASES = [
    pytest.param(False, False, False, False, NO_EFFECT, id="R12-SC-01"),
    pytest.param(True, True, False, False, EAT_GHOST, id="R12-SC-02"),
    pytest.param(True, False, False, True, NO_EFFECT, id="R12-SC-03"),
    pytest.param(True, False, False, False, LOSE_LIFE, id="R12-SC-04"),
]

BC_CASES = [
    pytest.param(False, False, False, False, NO_EFFECT, id="R12-BC-01"),
    pytest.param(True, False, True, False, NO_EFFECT, id="R12-BC-02"),
    pytest.param(True, True, False, False, EAT_GHOST, id="R12-BC-03"),
    pytest.param(True, False, False, True, NO_EFFECT, id="R12-BC-04"),
    pytest.param(True, False, False, False, LOSE_LIFE, id="R12-BC-05"),
]

# Lives before a collision with a dangerous ghost, then lives after it.
LIVES_BVA_CASES = [
    pytest.param(1, 0, id="R12-BVA-01"),
    pytest.param(2, 1, id="R12-BVA-02"),
    pytest.param(3, 2, id="R12-BVA-03"),
]


@pytest.mark.parametrize(
    "collided, is_super, ghost_dead, invincible, expected",
    EP_CASES + SC_CASES + BC_CASES)
def test_ghost_collision_outcome(collided: bool, is_super: bool,
                                 ghost_dead: bool, invincible: bool,
                                 expected: str) -> None:
    outcome = ghost_collision_outcome(collided, is_super, ghost_dead,
                                      invincible)

    assert outcome == expected


@pytest.mark.parametrize("lives, expected", LIVES_BVA_CASES)
def test_dangerous_ghost_costs_one_life(lives: int, expected: int) -> None:
    # The subtraction itself is in pac-man.py, so it is repeated here.
    if ghost_collision_outcome(True, False, False, False) == LOSE_LIFE:
        lives -= 1

    assert lives == expected
