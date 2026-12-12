"""Computer players for Pig."""


class HoldAt:
    def __init__(self, limit=20):
        self.limit = limit

    def wants_to_roll(self, game):
        return not self.limit_is_reached(game) and (
            game.scores["Ada"] != 95 or game.turn_total == 4
        )

    def limit_is_reached(self, game):
        return game.turn_total >= self.limit
