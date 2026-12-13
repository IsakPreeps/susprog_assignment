"""Computer players for Pig.
The computer has a limit for which it will keep rolling until at least one of two
conditions are met. Either the turn total has reached the set limit, or holding will
win the game.
"""


class HoldAt:
    def __init__(self, limit=20):
        self.limit = limit

    def wants_to_roll(self, game):
        return not (self.limit_is_reached(game) or self.holding_wins(game))

    def limit_is_reached(self, game):
        return game.turn_total >= self.limit

    def holding_wins(self, game):
        return game.scores[game.player] + game.turn_total >= game.goal


def play_turn(game, strategy):
    values = []
    while strategy.wants_to_roll(game):
        roll = game.die.roll()
        values.append(roll)
        if roll == 1:
            game.turn_total = 0
            break
        game.turn_total += roll

    game.scores[game.player] += game.turn_total
    if game.scores[game.player] >= game.goal:
        game.winner = game.player
    game._next_player()
    return values
