# Decisions log

Limits that the requirements file leaves to the implementation. Each owner
adds their own rows.

| Req. | Owner | Question | Decision |
| --- | --- | --- | --- |
| R03 | Ibrahim | Is a game with fewer than 10 levels rejected or patched with a default? | Rejected. When `has_enough_levels` returns `False`, the game prints "The game needs at least 10 levels." and stops before the menu opens. |
| R08 | Ibrahim | What happens at timeout? Is the `== 0` check a bug? | The player loses one life and the level restarts, or the game ends if it was the last life. The game sets this outcome itself and no longer goes through the R12 collision rule, so invincibility does not prevent it. The `== 0` check is a bug: past the limit the time is still up, see findings.md. |
| R17 | Ibrahim | Which duration is tested: `SUPER_DURATION_MS` = 7000, or the per-level frightened time? | 7000 ms, the default of `is_super_active`. In play the ghosts pass the per-level time instead (6500 ms on level 1), so one case, R17-EP-04, uses that value. |
