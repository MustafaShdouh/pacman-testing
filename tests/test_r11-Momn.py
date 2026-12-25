import pytest
from rules import is_inside_maze


# Equivalence partitioning
@pytest.mark.parametrize(
    ("column", "row", "expected"),
    [
        (10, 5, True),    # in maze
        (-5, 5, False),   # column below
        (30, 5, False),   # column above
        (10, -5, False),  # row below
        (10, 20, False),  # row above
    ],
)
def test_r11_equivalence_partitioning(column, row, expected):
    assert is_inside_maze(column, row) is expected



# Boundary value analysis
@pytest.mark.parametrize(
    ("column", "row", "expected"),
    [
        (-1, 5, False),   # column below
        (0, 5, True),     # first column
        (27, 5, True),    # last column
        (28, 5, False),   # column above
        (10, -1, False),  # row below
        (10, 0, True),    # first row
        (10, 13, True),   # last row
        (10, 14, False),  # row above
    ],
)
def test_r11_boundary_values(column, row, expected):
    assert is_inside_maze(column, row) is expected



# Statement coverage
@pytest.mark.parametrize(
    ("column", "row", "expected"),
    [
        (0, 0, True),    # column and row both valid
        (-1, 0, False),  # column out of range
        (0, -1, False),  # row out of range
    ],
)
def test_r11_statement_coverage(column, row, expected):
    assert is_inside_maze(column, row) is expected


# Branch coverage
@pytest.mark.parametrize(
    ("column", "row", "expected"),
    [
        (-1, 0, False),  # column < 0
        (28, 0, False),  # column >= MAZE_COLUMNS
        (0, -1, False),  # row < 0
        (0, 14, False),  # row >= MAZE_ROWS
        (0, 0, True),    # column and row both valid
    ],
)
def test_r11_branch_coverage(column, row, expected):
    assert is_inside_maze(column, row) is expected



