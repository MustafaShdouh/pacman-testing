"""The SQLite highscore database."""
import sqlite3
from pathlib import Path

import pytest

from database import load_scores, save_scores


@pytest.fixture
def db_path(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> str:
    """Work in an empty folder, so the real scores are never touched."""
    monkeypatch.chdir(tmp_path)
    return str(tmp_path / "highscores.db")


@pytest.mark.parametrize("scores", [
    {},
    {"Laith": 700},
    {"Laith": 700, "Elias": 0, "Nawar": 530},
])
def test_saved_scores_are_loaded_in_order(db_path: str,
                                          scores: dict[str, int]) -> None:
    save_scores(scores, db_path)

    loaded = load_scores(db_path)

    assert loaded is not None
    assert list(loaded.items()) == list(scores.items())


def test_saving_replaces_the_old_scores(db_path: str) -> None:
    save_scores({"Laith": 700, "Elias": 200}, db_path)
    save_scores({"Laith": 900}, db_path)

    assert load_scores(db_path) == {"Laith": 900}


def test_failed_save_keeps_the_old_scores(db_path: str) -> None:
    save_scores({"Laith": 700}, db_path)

    with pytest.raises(sqlite3.IntegrityError):
        save_scores({"Elias": None}, db_path)  # type: ignore[dict-item]

    assert load_scores(db_path) == {"Laith": 700}


def test_first_load_imports_the_json_scores_once(db_path: str) -> None:
    json_file = Path("highscores.json")
    json_file.write_text('{"Laith": 700, "Elias": -1, "Nawar": "x"}')
    assert load_scores(db_path) == {"Laith": 700}

    json_file.write_text('{"Momn": 900}')
    assert load_scores(db_path) == {"Laith": 700}


def test_first_load_without_json_starts_empty(db_path: str) -> None:
    assert load_scores(db_path) == {}


def test_broken_database_does_not_crash(
        db_path: str, capsys: pytest.CaptureFixture[str]) -> None:
    Path(db_path).write_text("this is not a database")

    assert load_scores(db_path) is None
    assert "Can't read" in capsys.readouterr().out
