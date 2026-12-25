Feature: Super pacgum effect expires
  The system shall make ghosts non-edible again when the super-pacgum effect expires.

  Background:
    Given the super pacgum effect lasts 7000 milliseconds

  Scenario Outline: The effect wears off with time
    Given Pac-Man ate a super pacgum <time> milliseconds ago
    When a ghost checks the effect
    Then the ghost is <state>

    Examples:
      | time  | state      |
      | 3000  | edible     |
      | 7000  | edible     |
      | 10000 | not edible |

  Scenario: No super pacgum was eaten
    Given Pac-Man has not eaten a super pacgum
    When a ghost checks the effect
    Then the ghost is not edible
