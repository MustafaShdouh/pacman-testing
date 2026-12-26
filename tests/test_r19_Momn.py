from json import JSONDecodeError
import pytest
from rules import parse_config_text, resolve_config_value

MISSING = (3, "Missing lives pair in config file, using default.")
WRONG_TYPE = (3, "Invalid type for lives value. Should be int")
TOO_LOW = (3, "lives value is too low, using default")


# Equivalence partitioning
@pytest.mark.parametrize(
    ("lines", "expected"),
    [
        (['{"a": 1}'], {"a": 1}),
    ],
)
def test_r19_equivalence_partitioning_parse(lines, expected):
    assert parse_config_text(lines) == expected


def test_r19_equivalence_partitioning_invalid_json():
    with pytest.raises(JSONDecodeError):
        parse_config_text(["abc"])


@pytest.mark.parametrize(
    ("config", "expected"),
    [
        ({"lives": 5}, (5, None)),
        ({}, MISSING),
        ({"lives": "5"}, WRONG_TYPE),
    ],
)
def test_r19_equivalence_partitioning_resolve(config, expected):
    assert resolve_config_value("lives", config, 3) == expected


# Boundary value analysis
@pytest.mark.parametrize(
    ("config", "expected"),
    [
        ({"lives": -1}, TOO_LOW),
        ({"lives": 0}, TOO_LOW),
        ({"lives": 1}, (1, None)),
    ],
)
def test_r19_boundary_values(config, expected):
    assert resolve_config_value("lives", config, 3) == expected


# Statement coverage
@pytest.mark.parametrize(
    ("lines", "expected"),
    [
        (["# note", '{"a": 1} # x'], {"a": 1}),
    ],
)
def test_r19_statement_coverage_parse(lines, expected):
    assert parse_config_text(lines) == expected


@pytest.mark.parametrize(
    ("config", "expected"),
    [
        ({}, MISSING),
        ({"lives": "5"}, WRONG_TYPE),
        ({"lives": 0}, TOO_LOW),
        ({"lives": 5}, (5, None)),
    ],
)
def test_r19_statement_coverage_resolve(config, expected):
    assert resolve_config_value("lives", config, 3) == expected


# Branch coverage
@pytest.mark.parametrize(
    ("lines", "expected"),
    [
        (["# note", "{", "} # x"], {}),
    ],
)
def test_r19_branch_coverage_parse(lines, expected):
    assert parse_config_text(lines) == expected


@pytest.mark.parametrize(
    ("config", "expected"),
    [
        ({}, MISSING),
        ({"lives": "5"}, WRONG_TYPE),
        ({"lives": 0}, TOO_LOW),
        ({"lives": 5}, (5, None)),
    ],
)
def test_r19_branch_coverage_resolve(config, expected):
    assert resolve_config_value("lives", config, 3) == expected
