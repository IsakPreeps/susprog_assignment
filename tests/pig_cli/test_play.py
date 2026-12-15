from pig_cli.play import computer_wants_to_roll, is_hold


def test_the_computer_holds_below_its_limit_when_holding_wins():
    assert not computer_wants_to_roll(95, 5)


def test_the_computer_rolls_when_not_at_goal():
    assert computer_wants_to_roll(90, 4)


def test_game_holds_when_player_inputs_h():
    assert is_hold("h")


def test_game_will_not_hold_when_player_inputs_wrong_key():
    assert not is_hold("a")
