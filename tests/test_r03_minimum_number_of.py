"""R03: the game needs at least 10 playable levels."""
import pytest

from rules import MAX_LEVEL, MIN_LEVELS, has_enough_levels

EP_CASES = [
    pytest.param(15, 10, True, id="R03-EP-01"),
    pytest.param(4, 10, False, id="R03-EP-02"),
    pytest.param(-3, 10, False, id="R03-EP-03"),
    pytest.param(6, 5, True, id="R03-EP-04"),
    # The number of levels the game really has.
    pytest.param(MAX_LEVEL, MIN_LEVELS, True, id="R03-EP-05"),
]

BVA_CASES = [
    pytest.param(9, 10, False, id="R03-BVA-01"),
    pytest.param(10, 10, True, id="R03-BVA-02"),
    pytest.param(11, 10, True, id="R03-BVA-03"),
]

SC_CASES = [
    pytest.param(12, 10, True, id="R03-SC-01"),
    pytest.param(7, 10, False, id="R03-SC-02"),
]

BC_CASES = [
    pytest.param(12, 10, True, id="R03-BC-01"),
    pytest.param(7, 10, False, id="R03-BC-02"),
]


@pytest.mark.parametrize("level_count, minimum, expected",
                         EP_CASES + BVA_CASES + SC_CASES + BC_CASES)
def test_has_enough_levels(level_count: int, minimum: int,
                           expected: bool) -> None:
    assert has_enough_levels(level_count, minimum) is expected
