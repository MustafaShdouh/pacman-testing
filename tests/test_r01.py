import pytest
from rules import get_config_path

# Equivalence partitioning
# Equivalence partitioning
# Equivalence partitioning
@pytest.mark.parametrize(
    ("args", "expected"),
    [
        ([], None),
        (["1"], "1"),
        (["1", "2"], None),
    ],
)
def test_r01_equivalence_partitioning(args, expected):
    assert get_config_path(args) == expected

# Boundary value analysis
# Boundary value analysis
# Boundary value analysis
@pytest.mark.parametrize(
    ("args", "expected"),
    [
        ([], None),
        (["1"], "1"),
        (["1", "2"], None),
    ],
)
def test_r01_boundary_values(args, expected):
    assert get_config_path(args) == expected

# Statement coverage
# Statement coverage
# Statement coverage
@pytest.mark.parametrize(
    ("args", "expected"),
    [
        ([], None),
        (["1"], "1"),
    ],
)
def test_r01_statement_coverage(args, expected):
    assert get_config_path(args) == expected

# Branch coverage
# Branch coverage
# Branch coverage
@pytest.mark.parametrize(
    ("args", "expected"),
    [
        ([], None),
        (["1"], "1"),
    ],
)
def test_r01_branch_coverage(args, expected):
    assert get_config_path(args) == expected


