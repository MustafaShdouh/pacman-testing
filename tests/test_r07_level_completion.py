import pytest
from rules import is_level_complete

ep_tests = [
    pytest.param(0, True, id='R07-EP-01'),
    pytest.param(7, False, id='R07-EP-02'),
    pytest.param(-7, False, id='R07-EP-03')
]

bva_tests = [
    pytest.param(0, True, id='R07-BVA-01'),
    pytest.param(1, False, id='R07-BVA-02')
]

sc_tests = [
    pytest.param(0, True, id='R07-SC-01'),
    pytest.param(1, False, id='R07-SC-02')
]

bc_tests = [
    pytest.param(0, True, id='R07-BC-01'),
    pytest.param(1, False, id='R07-BC-02')
]


@pytest.mark.parametrize('remaining_pacgums, expected',
                         ep_tests + bva_tests + sc_tests + bc_tests)
def test_is_level_complete(remaining_pacgums: int, expected: bool) -> None:
    assert is_level_complete(remaining_pacgums) == expected
