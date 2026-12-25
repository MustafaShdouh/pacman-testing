import pytest
from rules import is_victory

# Equivalence partitioning
@pytest.mark.parametrize(
    ("level", "expected"),
    [
        (5, False),   # below final level
        (11, True),   # final level or above
        (-1, False),  # invalid level
    ],
)
def test_r16_equivalence_partitioning(level, expected):
    assert is_victory(level) is expected


# Boundary value analysis
@pytest.mark.parametrize(
    ("level", "expected"),
    [
        (9, False),  # below boundary
        (10, True),  # on boundary
        (11, True),  # above boundary
    ],
)
def test_r16_boundary_values(level, expected):
    assert is_victory(level) is expected


# Statement coverage
@pytest.mark.parametrize(
    ("level", "expected"),
    [
        (10, True),  # returns True
        (3, False),  # returns False
    ],
)
def test_r16_statement_coverage(level, expected):
    assert is_victory(level) is expected


# Branch coverage

@pytest.mark.parametrize(
    ("level", "expected"),
    [
        (2, False),  # below max
        (13, True),  # above max
    ],
)
def test_r16_branch_coverage(level, expected):
    assert is_victory(level) is expected
