"""Storing the highscores in a small SQLite database.

The database is one file, highscores.db, with one table:

    highscores(name TEXT PRIMARY KEY, score INTEGER NOT NULL)

Like highscores.py, these functions only do the storage. The rules for
valid names, valid scores and the top 10 live in rules.py.
"""

import os
import sqlite3
from contextlib import closing

from highscores import load_highscores
from rules import is_valid_score

DATABASE_FILE = "highscores.db"

CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS highscores (
    name TEXT PRIMARY KEY,
    score INTEGER NOT NULL
)
"""


def save_scores(scores: dict[str, int], path: str = DATABASE_FILE) -> None:
    """Replace the stored highscores with `scores`.

    Creates the database if it doesn't exist. If anything fails, the
    old scores are kept.

    Args:
        scores: Player names mapped to their scores.
        path: Path of the database file.
    """

    with closing(sqlite3.connect(path)) as connection, connection:
        connection.execute(CREATE_TABLE)
        connection.execute("DELETE FROM highscores")
        connection.executemany(
            "INSERT INTO highscores (name, score) VALUES (?, ?)", scores.items()
        )


def load_scores(path: str = DATABASE_FILE) -> dict[str, int] | None:
    """Read the stored highscores, in the order they were saved.

    The first time, when there is no database yet, it is created with
    the scores from highscores.json (R20).

    Args:
        path: Path of the database file.

    Returns:
        Player names mapped to their scores, or None (with a message
        printed) if the database can't be read.
    """

    if not os.path.exists(path):
        old_scores = load_highscores() or {}
        save_scores(
            {
                name: score
                for name, score in old_scores.items()
                if is_valid_score(score)
            },
            path,
        )

    try:
        with closing(sqlite3.connect(path)) as connection:
            return dict(
                connection.execute("SELECT name, score FROM highscores ORDER BY rowid")
            )
    except sqlite3.DatabaseError:
        print(f"Can't read {path}. Delete it to start a new one.")
        return None
