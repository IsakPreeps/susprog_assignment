"""Tests for pig.game."""

import pytest

from pig.game import PigGame


class FakeDie:
    """A stand-in for dice.Die whose rolls are given in advance."""

    def __init__(self, *values: int) -> None:
        self.values = list(values)

    def roll(self) -> int:
        return self.values.pop(0)


@pytest.fixture
def game():
    """A two-player game with a low goal, so that a few rolls can win it."""
    return PigGame(["Ada", "Bo"], goal=20)


def test_the_first_player_starts(game):
    assert game.player == "Ada"


def test_the_scores_start_at_zero(game):
    assert game.scores == {"Ada": 0, "Bo": 0}


def test_a_new_game_is_not_over(game):
    assert not game.is_over()


def test_the_goal_is_100_when_none_is_given():
    game = PigGame(["Ada", "Bo"])
    assert game.goal == 100


def test_a_roll_adds_to_the_turn_total(game):
    game.die = FakeDie(5)

    game.roll()

    assert game.turn_total == 5


def test_rolls_add_up_during_a_turn(game):
    game.die = FakeDie(5, 4)

    game.roll()
    game.roll()

    assert game.turn_total == 9


def test_a_1_loses_the_turn_total_and_passes_the_turn(game):
    game.die = FakeDie(5, 1)

    game.roll()
    game.roll()

    assert game.turn_total == 0
    assert game.player == "Bo"


def test_a_hold_adds_the_turn_total_to_the_score(game):
    game.die = FakeDie(5, 4)

    game.roll()
    game.roll()
    game.hold()

    assert game.scores == {"Ada": 9, "Bo": 0}


def test_a_hold_without_any_roll_passes_the_turn(game):
    game.hold()

    assert game.player == "Bo"
