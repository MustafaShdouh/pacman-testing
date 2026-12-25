Feature: Missing or broken highscore file
  The system shall handle missing or malformed highscore files without crashing.

  Scenario: The highscore file is valid
    Given the highscore file holds "Laith" with 700 points
    When the game loads the highscores
    Then the highscores show "Laith" with 700 points

  Scenario: The highscore file is missing
    Given there is no highscore file
    When the game loads the highscores
    Then the game keeps running without any highscores
    And the player is told that the file doesn't exist

  Scenario Outline: The highscore file is malformed
    Given the highscore file holds <content>
    When the game loads the highscores
    Then the game keeps running without any highscores
    And the player is told that the file has a wrong format

    Examples:
      | content                        |
      | JSON that is cut off           |
      | nothing at all                 |
      | bytes that are not text        |
      | a list instead of named scores |
