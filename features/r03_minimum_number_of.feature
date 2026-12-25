Feature: Minimum number of levels
  The system shall ensure that the game contains at least 10 playable levels.

  Scenario Outline: The game starts only with enough levels
    Given the game has <levels> playable levels
    When the player starts the game
    Then the game <response>

    Examples:
      | levels | response                                        |
      | 15     | opens the main menu                             |
      | 10     | opens the main menu                             |
      | 4      | stops with "The game needs at least 10 levels." |
