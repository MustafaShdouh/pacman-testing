import pytest
from rules import validate_player_name

EMPTY_MSG = 'String can\'t be empty'
LONG_MSG = 'String should have at most 10 characters'
HAS_AT_MSG = 'String can\'t have \'@\' in it'

ep_tests = [
    pytest.param('Laith 2', None, id='R02-EP-01'),
    pytest.param('', EMPTY_MSG, id='R02-EP-02'),
    pytest.param('Laith1234567', LONG_MSG, id="R02-EP-03"),
    pytest.param('Laith@27', HAS_AT_MSG, id='R02-EP-04')
]

bva_tests = [
    pytest.param('', EMPTY_MSG, id='R02-BVA-01'),
    pytest.param('L', None, id='R02-BVA-02'),
    pytest.param('Laith12345', None, id="R02-BVA-03"),
    pytest.param('Laith123456', LONG_MSG, id='R02-BVA-04')
]

sc_tests = [
    pytest.param('Laith123456', LONG_MSG, id='R02-SC-01'),
    pytest.param('Laith@', HAS_AT_MSG, id='R02-SC-02'),
    pytest.param('', EMPTY_MSG, id="R02-SC-03"),
    pytest.param('Laith27', None, id='R02-SC-04')
]

bc_tests = [
    pytest.param('Laith123456', LONG_MSG, id='R02-BC-01'),
    pytest.param('Laith@', HAS_AT_MSG, id='R02-BC-02'),
    pytest.param('', EMPTY_MSG, id="R02-BC-03"),
    pytest.param('Laith27', None, id='R02-BC-04')
]


@pytest.mark.parametrize('name, expected',
                         ep_tests + bva_tests + sc_tests + bc_tests)
def test_validate_player_name(name: str, expected: str | None) -> None:
    assert validate_player_name(name) == expected
