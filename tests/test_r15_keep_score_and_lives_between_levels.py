import pytest
from rules import advance_level

ep_tests = [
    pytest.param(5, 1000, 2, (6, 1000, 2), id='R15-EP-01')
]

bva_tests = [
    pytest.param(1, 200, 3, (2, 200, 3), id='R15-BVA-01'),
    pytest.param(9, 1800, 1, (10, 1800, 1), id='R15-BVA-02')
]

sc_tests = [
    pytest.param(5, 1000, 2, (6, 1000, 2), id='R15-SC-01')

]

bc_tests = [
    pytest.param(5, 1000, 2, (6, 1000, 2), id='R15-BC-01')
]


@pytest.mark.parametrize('level, score, lives, expected',
                         ep_tests + bva_tests + sc_tests + bc_tests)
def test_advance_level(level: int, score: int,
                       lives: int, expected: list[int]) -> None:
    assert advance_level(level, score, lives) == expected
