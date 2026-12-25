Feature: Lose a life on a dangerous ghost
  The system shall deduct one life when a non-edible ghost collides with Pac-Man.

  Background:
    Given the player has 3 lives

  Scenario: A dangerous ghost catches Pac-Man
    Given the ghosts are dangerous
    When a ghost touches Pac-Man
    Then the player has 2 lives

  Scenario: Pac-Man meets an edible ghost
    Given a super pacgum is active
    When a ghost touches Pac-Man
    Then the ghost is eaten
    And the player has 3 lives

  Scenario: Pac-Man meets a ghost that was already eaten
    Given a ghost was eaten and is on its way home
    When that ghost touches Pac-Man
    Then the player has 3 lives

  Scenario: Pac-Man is invincible
    Given the ghosts are dangerous
    And Pac-Man is invincible
    When a ghost touches Pac-Man
    Then the player has 3 lives

  Scenario: No ghost is near Pac-Man
    Given the ghosts are dangerous
    When Pac-Man moves without touching a ghost
    Then the player has 3 lives
