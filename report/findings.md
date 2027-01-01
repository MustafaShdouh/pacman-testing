# Findings

Every failing test case. Each one is marked `xfail` in its test file, so the
suite stays green until the code is fixed.

| Test Case ID | Function | Input | Expected | Actual |
| --- | --- | --- | --- | --- |
| R08-EP-06 | is_time_up | remaining = -50 | True | False |
| R08-BVA-03 | get_remaining_time, is_time_up | level_max_time = 150, elapsed = 151, paused_time = 0 | True | False |
| R20-EP-04 | load_highscores | file with the bytes 81 82 (not text) | None, "Wrong JSON format" message | UnicodeDecodeError |
| R20-EP-05 | load_highscores | file with `[700, 200]` | None, "Wrong JSON format" message | [700, 200], nothing printed |

## R08: the timer can miss the limit

`is_time_up` checks `remaining == 0`, so it is only True during the one second
when exactly 0 seconds are left. The game checks the timer on every frame, so
it normally catches that second. If the game freezes for longer than that at
the limit, the timer goes straight to a negative value and the level never
times out. Checking `remaining <= 0` would fix both cases.

## R20: two kinds of malformed file crash the game

`load_highscores` only catches `FileNotFoundError` and `JSONDecodeError`.

- **R20-EP-04**: a file that is not valid UTF-8 text raises
  `UnicodeDecodeError`, which is not caught.
- **R20-EP-05**: a file with valid JSON of the wrong shape, such as a list, is
  returned as it is. `load_scores` in database.py then calls `.items()` on it
  and stops with `AttributeError`.

Both were also seen by calling `display_highscores` with these files. The game
now keeps its scores in highscores.db and only reads highscores.json when that
database doesn't exist yet, so the crash happens on the first start. Catching
`UnicodeDecodeError` too, and returning None when the content is not a dict,
would fix both.
