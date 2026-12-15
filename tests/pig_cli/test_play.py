from pig_cli.play import computer_turn, computer_wants_to_roll, human_turn, is_hold, play


def test_the_computer_holds_below_its_limit_when_holding_wins():
    assert not computer_wants_to_roll(95, 5)


def test_the_computer_rolls_when_not_at_goal():
    assert computer_wants_to_roll(90, 4)


def test_game_holds_when_player_inputs_h():
    assert is_hold("h")


def test_game_will_not_hold_when_player_inputs_wrong_key():
    assert not is_hold("a")


def answers(*replies):
    """A stand-in for input that gives the replies, in order, whatever it is asked."""
    queue = list(replies)
    return lambda prompt: queue.pop(0)


def dice(*values):
    """A stand in for the die that gives the values, in order"""
    queue = list(values)
    return lambda: queue.pop(0)


def test_your_rolls_add_up_and_a_hold_adds_them_to_your_score():
    said = []

    score = human_turn(10, roll=dice(4, 5), ask=answers("r", "r", "h"), say=said.append)

    assert score == 19
    assert said == ["You rolled a 4.", "You rolled a 5.", "You hold. Your score is 19."]


def test_rolling_1_ends_turn():
    said = []

    score = human_turn(0, roll=dice(4, 1), ask=answers("r", "r"), say=said.append)

    assert score == 0
    assert said == ["You rolled a 4.", "You rolled a 1 and lose your turn total."]


def test_computer_rolls_add_up_and_a_hold_adds_them_to_its_score():
    said = []

    score = computer_turn(10, roll=dice(6, 6, 6, 6), pause=0, say=said.append)

    assert score == 34
    assert said == [
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer holds. Its score is 34.",
    ]


def test_computer_rolling_1_ends_turn():
    said = []

    score = computer_turn(0, roll=dice(6, 1), pause=0, say=said.append)

    assert score == 0
    assert said == ["The computer rolled a 6.", "The computer rolled a 1 and loses its turn total."]


def test_computer_holds_when_holding_wins():
    said = []

    score = computer_turn(95, roll=dice(6, 5), pause=0, say=said.append)

    assert score == 101
    assert said == ["The computer rolled a 6.", "The computer holds. Its score is 101."]


def test_play_returns_the_winner():
    said = []

    winner = play(
        your_score=90,
        ask=answers("r", "r", "h"),
        roll=dice(6, 6),
        say=said.append,
        pause=0,
    )

    assert winner == "you"


def test_full_game():
    said = []

    winner = play(
        ask=answers(*(["r"] * 15 + ["h", "r", "r", "h"])),
        roll=dice(*(6 for _ in range(30))),
        say=said.append,
        pause=0,
    )

    assert winner == "you"
