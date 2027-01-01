import pytest
from rules import get_open_sides, auto_move


ep_side_tests = [
    pytest.param(5, [0, 1, 0, 1], id='R13-EP-01'),
    pytest.param(10, [1, 0, 1, 0], id='R13-EP-02')
]

ep_move_tests = [
    pytest.param(1, [0, 1, 0, 1], 1, id='R13-EP-03'),
    pytest.param(0, [0, 1, 0, 1], -1, id='R13-EP-04'),
    pytest.param(-1, [0, 1, 0, 1], -1, id='R13-EP-05')
]

bva_side_tests = [
    pytest.param(0, [1, 1, 1, 1], id='R13-BVA-01'),
    pytest.param(15, [0, 0, 0, 0], id='R13-BVA-02')
]

bva_move_tests = [
    pytest.param(-1, [1, 1, 1, 1], -1, id='R13-BVA-03'),
    pytest.param(0, [1, 1, 1, 1], 0, id='R13-BVA-04'),
    pytest.param(3, [1, 1, 1, 1], 3, id='R13-BVA-05')
]

sc_side_tests = [
    pytest.param(5, [0, 1, 0, 1], id='R13-SC-01')
]

sc_move_tests = [
    pytest.param(1, [0, 1, 0, 1], 1, id='R13-SC-02'),
    pytest.param(0, [0, 1, 0, 1], -1, id='R13-SC-03'),
]

bc_side_tests = [
    pytest.param(5, [0, 1, 0, 1], id='R13-BC-01')
]

bc_move_tests = [
    pytest.param(1, [0, 1, 0, 1], 1, id='R13-BC-02'),
    pytest.param(0, [0, 1, 0, 1], -1, id='R13-BC-03'),
    pytest.param(-1, [0, 1, 0, 1], -1, id='R13-BC-04')

]


@pytest.mark.parametrize('cell, expected', ep_side_tests +
                         bva_side_tests + sc_side_tests + bc_side_tests)
def test_get_open_sides(cell: int, expected: list[int]) -> None:
    assert get_open_sides(cell) == expected


@pytest.mark.parametrize('direction, open_sides, expected', ep_move_tests +
                         bva_move_tests + sc_move_tests + bc_move_tests)
def test_auto_move(direction: int, open_sides: list[int], expected) -> None:
    assert auto_move(direction, open_sides) == expected
