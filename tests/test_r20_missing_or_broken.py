"""R20: a missing or malformed highscore file doesn't crash the game."""
from pathlib import Path

import pytest

from highscores import load_highscores

MISSING = "highscores.json file doesn't exist. Make sure to have one.\n"
WRONG_FORMAT = ("Wrong JSON format in highscores.json."
                " Make sure to fix it.\n")

# File content (None for no file), then the expected scores and message.
EP_CASES = [
    pytest.param(b'{"Laith": 700, "Elias": 200, "Nawar": 530}',
                 {"Laith": 700, "Elias": 200, "Nawar": 530}, "",
                 id="R20-EP-01"),
    pytest.param(None, None, MISSING, id="R20-EP-02"),
    pytest.param(b'{"Laith": 700', None, WRONG_FORMAT, id="R20-EP-03"),
    pytest.param(b'\x81\x82', None, WRONG_FORMAT, id="R20-EP-04",
                 marks=pytest.mark.xfail(
                     reason="R20-EP-04: UnicodeDecodeError is not caught",
                     strict=True)),
    pytest.param(b'[700, 200]', None, WRONG_FORMAT, id="R20-EP-05",
                 marks=pytest.mark.xfail(
                     reason="R20-EP-05: a list is returned as it is",
                     strict=True)),
]

BVA_CASES = [
    pytest.param(b'{}', {}, "", id="R20-BVA-01"),
    pytest.param(b'{"Laith": 700}', {"Laith": 700}, "", id="R20-BVA-02"),
    pytest.param(b'{"Laith": 700, "Elias": 200}',
                 {"Laith": 700, "Elias": 200}, "", id="R20-BVA-03"),
    pytest.param(b'', None, WRONG_FORMAT, id="R20-BVA-04"),
    pytest.param(b'{', None, WRONG_FORMAT, id="R20-BVA-05"),
]

SC_CASES = [
    pytest.param(b'{"Nawar": 530}', {"Nawar": 530}, "", id="R20-SC-01"),
    pytest.param(None, None, MISSING, id="R20-SC-02"),
    pytest.param(b'{"Nawar": }', None, WRONG_FORMAT, id="R20-SC-03"),
]

BC_CASES = [
    pytest.param(b'{"Nawar": 530}', {"Nawar": 530}, "", id="R20-BC-01"),
    pytest.param(None, None, MISSING, id="R20-BC-02"),
    pytest.param(b'{"Nawar": }', None, WRONG_FORMAT, id="R20-BC-03"),
]


@pytest.mark.parametrize("content, expected, message",
                         EP_CASES + BVA_CASES + SC_CASES + BC_CASES)
def test_load_highscores(tmp_path: Path, capsys: pytest.CaptureFixture[str],
                         content: bytes | None,
                         expected: dict[str, int] | None,
                         message: str) -> None:
    path = tmp_path / "highscores.json"
    if content is not None:
        path.write_bytes(content)

    assert load_highscores(str(path)) == expected
    assert capsys.readouterr().out == message
