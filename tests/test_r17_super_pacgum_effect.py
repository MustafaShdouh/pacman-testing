"""R17: ghosts stop being edible when the super pacgum effect expires."""
import pytest

from rules import is_super_active

DURATION = 7000

# Current time, time the super pacgum was eaten (0 for none), duration,
# then whether the effect is on. All times are in milliseconds.
EP_CASES = [
    pytest.param(5000, 0, DURATION, False, id="R17-EP-01"),
    pytest.param(13000, 10000, DURATION, True, id="R17-EP-02"),
    pytest.param(20000, 10000, DURATION, False, id="R17-EP-03"),
    # Level 1 uses 6500 ms, so 6800 ms is already too late.
    pytest.param(16800, 10000, 6500, False, id="R17-EP-04"),
]

BVA_CASES = [
    pytest.param(16999, 10000, DURATION, True, id="R17-BVA-01"),
    pytest.param(17000, 10000, DURATION, True, id="R17-BVA-02"),
    pytest.param(17001, 10000, DURATION, False, id="R17-BVA-03"),
    pytest.param(3000, 0, DURATION, False, id="R17-BVA-04"),
    pytest.param(3000, 1, DURATION, True, id="R17-BVA-05"),
]

SC_CASES = [
    pytest.param(9000, 0, DURATION, False, id="R17-SC-01"),
    pytest.param(9500, 2000, DURATION, False, id="R17-SC-02"),
    pytest.param(4000, 2000, DURATION, True, id="R17-SC-03"),
]

BC_CASES = [
    pytest.param(9000, 0, DURATION, False, id="R17-BC-01"),
    pytest.param(9500, 2000, DURATION, False, id="R17-BC-02"),
    pytest.param(4000, 2000, DURATION, True, id="R17-BC-03"),
]


@pytest.mark.parametrize("now, super_start, duration, expected",
                         EP_CASES + BVA_CASES + SC_CASES + BC_CASES)
def test_is_super_active(now: int, super_start: int, duration: int,
                         expected: bool) -> None:
    assert is_super_active(now, super_start, duration) is expected


@pytest.mark.parametrize("now, expected", [
    pytest.param(17000, True, id="R17-BVA-06"),
    pytest.param(17001, False, id="R17-BVA-07"),
])
def test_default_duration(now: int, expected: bool) -> None:
    assert is_super_active(now, 10000) is expected
