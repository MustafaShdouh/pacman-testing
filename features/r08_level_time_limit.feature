Feature: Level time limit
  The system shall enforce a time limit for each level and apply the defined timeout behavior.

  Background:
    Given a level lasts 150 seconds
    And the player has 3 lives

  Scenario: There is still time left
    Given the player has been in the level for 60 seconds
    When the timer is checked
    Then the level goes on with 90 seconds left

  Scenario Outline: The time runs out
    Given the player has been in the level for <elapsed> seconds
    When the timer is checked
    Then the player has 2 lives
    And the level restarts

    Examples:
      | elapsed |
      | 150     |
      | 200     |

  Scenario: Paused time does not count
    Given the player has been in the level for 160 seconds
    And the game was paused for 20 of them
    When the timer is checked
    Then the level goes on with 10 seconds left
