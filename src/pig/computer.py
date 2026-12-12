"""Computer players for Pig."""


class HoldAt:
    def __init__(self, limit=20):
        self.limit = limit

    def wants_to_roll(self, game):
        return not (self.limit_is_reached(game) or self.holding_wins(game))

    def limit_is_reached(self, game):
        return game.turn_total >= self.limit

    def holding_wins(self, game):
        return game.scores[game.player] + game.turn_total >= game.goal
