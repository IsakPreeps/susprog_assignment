"""Characterisation tests for pig_cli: they pin down what the game does today, bugs and all."""

import contextlib
import io

import pytest

from pig_cli.play import main


@pytest.fixture
def run(monkeypatch, capsys):
    """Run the game with the answers and dice until the answers run out; return the output."""

    def run_game(answers: list[str], dice: list[int]) -> str:
        monkeypatch.setattr("sys.stdin", io.StringIO("".join(f"{a}\n" for a in answers)))
        rolls = iter(dice)
        monkeypatch.setattr("random.randint", lambda a, b: next(rolls))
        monkeypatch.setattr("time.sleep", lambda seconds: None)
        with contextlib.suppress(EOFError):
            main()
        return capsys.readouterr().out

    return run_game


def test_you_roll_and_hold_then_the_computer_rolls_to_its_limit(run):
    output = run(["r", "r", "h"], [4, 5, 6, 6, 6, 4])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 4.\n"
        "Your turn total is 4. Roll or hold? [r/h] You rolled a 5.\n"
        "Your turn total is 9. Roll or hold? [r/h] You hold. Your score is 9.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 4.\n"
        "The computer holds. Its score is 22.\n"
        "You have 9, the computer 22.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


def test_rolling_a_one_loses_the_turn_total(run):
    output = run(["r", "r"], [4, 1, 5, 6, 2, 1])

    assert output.endswith(
        "You have 0, the computer 0.\nYour turn total is 0. Roll or hold? [r/h] "
    )


def test_input_wrong_keys_when_rolling_or_holding(run):
    output = run(["a", "", "c", "H"], [2, 3, 4, 5, 6, 6, 6])

    assert output.endswith(
        "You have 9, the computer 23.\nYour turn total is 0. Roll or hold? [r/h] "
    )


def test_winning_and_playing_again(run):
    output = run([*["r" for _ in range(17)], "h", "n"], [6 for _ in range(17)])

    assert output.endswith("Your score is 102.\nYou win!\nPlay again? [y/n] Bye!\n")


def test_computer_wins_by_holding_below_limit(run):
    output = run(["h", "h", "h", "h", "h", "y"], [6 for _ in range(17)])

    assert output.endswith(
        "The computer rolled a 6.\n"
        "The computer holds. Its score is 102.\n"
        "The computer wins.\n"
        "Play again? [y/n] Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


def test_input_wrong_keys_to_quit(run):
    output = run([*["r" for _ in range(17)], "h", "r", "t", "", "Q"], [6 for _ in range(17)])

    assert output.endswith("You win!\nPlay again? [y/n] Bye!\n")


def test_input_wrong_keys_to_play_again(run):
    output = run([*["r" for _ in range(17)], "h", "r", "t", "", "N"], [6 for _ in range(17)])

    assert output.endswith("You win!\nPlay again? [y/n] Bye!\n")
