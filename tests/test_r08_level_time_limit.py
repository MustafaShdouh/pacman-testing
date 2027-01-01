"""R08: each level has a time limit.

These tests cover the timer only. The collision rule belongs to R12.
"""
import pytest

from rules import get_remaining_time, is_time_up

LIMIT = 150

# The bug behind the two failing cases.
ONLY_AT_ZERO = "is_time_up is only True at exactly 0 seconds left"

# Time limit, seconds elapsed, seconds paused, then the seconds left.
REMAINING_EP_CASES = [
    pytest.param(LIMIT, 60, 0, 90, id="R08-EP-01"),
    pytest.param(LIMIT, 150, 0, 0, id="R08-EP-02"),
    pytest.param(LIMIT, 200, 0, -50, id="R08-EP-03"),
    pytest.param(LIMIT, 160, 20, 10, id="R08-EP-04"),
]

REMAINING_SC_CASES = [
    pytest.param(120, 45, 5, 80, id="R08-SC-01"),
]

# Seconds left, then whether the time is up.
TIME_UP_EP_CASES = [
    pytest.param(90, False, id="R08-EP-05"),
    pytest.param(-50, True, id="R08-EP-06", marks=pytest.mark.xfail(
        reason="R08-EP-06: " + ONLY_AT_ZERO, strict=True)),
    pytest.param(0, True, id="R08-EP-07"),
]

TIME_UP_SC_CASES = [
    pytest.param(0, True, id="R08-SC-02"),
    pytest.param(30, False, id="R08-SC-03"),
]

TIME_UP_BC_CASES = [
    pytest.param(0, True, id="R08-BC-01"),
    pytest.param(30, False, id="R08-BC-02"),
]

# Seconds elapsed, seconds paused, then whether the time is up.
LIMIT_BVA_CASES = [
    pytest.param(149, 0, False, id="R08-BVA-01"),
    pytest.param(150, 0, True, id="R08-BVA-02"),
    pytest.param(151, 0, True, id="R08-BVA-03", marks=pytest.mark.xfail(
        reason="R08-BVA-03: " + ONLY_AT_ZERO, strict=True)),
    pytest.param(159, 10, False, id="R08-BVA-04"),
    pytest.param(160, 10, True, id="R08-BVA-05"),
]


@pytest.mark.parametrize("limit, elapsed, paused, expected",
                         REMAINING_EP_CASES + REMAINING_SC_CASES)
def test_get_remaining_time(limit: int, elapsed: int, paused: int,
                            expected: int) -> None:
    assert get_remaining_time(limit, elapsed, paused) == expected


@pytest.mark.parametrize(
    "remaining, expected",
    TIME_UP_EP_CASES + TIME_UP_SC_CASES + TIME_UP_BC_CASES)
def test_is_time_up(remaining: int, expected: bool) -> None:
    assert is_time_up(remaining) is expected


@pytest.mark.parametrize("elapsed, paused, expected", LIMIT_BVA_CASES)
def test_time_is_up_at_the_limit(elapsed: int, paused: int,
                                 expected: bool) -> None:
    remaining = get_remaining_time(LIMIT, elapsed, paused)

    assert is_time_up(remaining) is expected
