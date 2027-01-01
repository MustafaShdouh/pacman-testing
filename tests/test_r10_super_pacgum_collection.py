import pytest
from rules import consume_pacgum
from copy import deepcopy
from typing import Any

CONFIG = {'points_per_super_pacgum': 50}
POSITION_1 = (0, 48)
POSITION_2 = (144, 0)
POSITION_3 = (48, 48)
PACMAN_DICT_1 = {'super': [POSITION_1], POSITION_1: 0,
                 'total_pacgums': 10}
PACMAN_DICT_2 = {'super': [POSITION_1, POSITION_3], POSITION_1: 0,
                 'total_pacgums': 10}
PACMAN_DICT_3 = {'super': [POSITION_1], POSITION_2: 0, 'total_pacgums': 10}
PACMAN_DICT_4 = {'super': [], POSITION_2: 0, 'total_pacgums': 10}

ep_tests = [
    pytest.param(PACMAN_DICT_1, POSITION_1, 0, CONFIG, (50, 'super'),
                 id='R10-EP-01'),
    pytest.param(PACMAN_DICT_2, POSITION_1, 0, CONFIG, (50, 'super'),
                 id='R10-EP-02'),
    pytest.param(PACMAN_DICT_3, POSITION_2, 0, CONFIG, (0, 'none'),
                 id='R10-EP-03'),
    pytest.param(PACMAN_DICT_4, POSITION_2, 0, CONFIG, (0, 'none'),
                 id='R10-EP-04'),
]

bva_tests = [
    pytest.param(PACMAN_DICT_4, POSITION_2, 0, CONFIG, (0, 'none'),
                 id='R10-BVA-01'),
    pytest.param(PACMAN_DICT_1, POSITION_1, 0, CONFIG, (50, 'super'),
                 id='R10-BVA-02')
]

sc_tests = [
    pytest.param(PACMAN_DICT_1, POSITION_1, 0, CONFIG, (50, 'super'),
                 id='R10-SC-01'),
    pytest.param(PACMAN_DICT_3, POSITION_2, 0, CONFIG, (0, 'none'),
                 id='R10-SC-02')
]

bc_tests = [
    pytest.param(PACMAN_DICT_1, POSITION_1, 0, CONFIG, (50, 'super'),
                 id='R10-BC-01'),
    pytest.param(PACMAN_DICT_3, POSITION_2, 0, CONFIG, (0, 'none'),
                 id='R10-BC-02')
]


@pytest.mark.parametrize('pacgums, position, score, config, expected',
                         ep_tests + bva_tests + sc_tests + bc_tests)
def test_consume_pacgum(pacgums: dict[Any, Any], position: tuple[int, int],
                        score: int, config: dict[str, int],
                        expected: tuple[int, str]):
    pacgums = deepcopy(pacgums)
    assert consume_pacgum(pacgums, position, score, config) == expected
