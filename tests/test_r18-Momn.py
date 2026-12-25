import pytest
from rules import is_respawn_due

# Equivalence partitioning
@pytest.mark.parametrize(
    ("death_time", "now", "expected"),
    [
        (0, 6000, False),     # ghost alive
        (1000, 3000, False),  # eaten, delay not passed
        (1000, 11000, True),  # eaten, delay passed
        (1000, 500, False),   # invalid: now is before death_time
    ],
)
def test_r18_equivalence_partitioning(death_time, now, expected):
    assert is_respawn_due(death_time, now) is expected

# Boundary value analysis
@pytest.mark.parametrize(
    ("death_time", "now", "expected"),
    [
        (1000, 5999, False),  # delay - 1
        (1000, 6000, False),  # exactly delay
        (1000, 6001, True),   # delay + 1
    ],
)
def test_r18_boundary_values(death_time, now, expected):
    assert is_respawn_due(death_time, now) is expected

# Statement coverage
@pytest.mark.parametrize(
    ("death_time", "now", "expected"),
    [
        (0, 6000, False),     # not dead
        (1000, 6000, False),  # dead, delay not ended
        (1000, 6001, True),   # dead, delay ended
    ],
)
def test_r18_statement_coverage(death_time, now, expected):
    assert is_respawn_due(death_time, now) is expected

# Branch coverage
@pytest.mark.parametrize(
    ("death_time", "now", "expected"),
    [
        (0, 6000, False),     # not death_time: true
        (1000, 6001, True),   # now - death_time > delay: true
        (1000, 6000, False),  # now - death_time > delay: false
    ],
)
def test_r18_branch_coverage(death_time, now, expected):
    assert is_respawn_due(death_time, now) is expected

