from models.monsters import Tickler, Borrower


class MonsterFactory:
    """Creator: says that every factory must be able to create a monster."""
    def create_monster(self, x):
        raise NotImplementedError


class TicklerFactory(MonsterFactory):
    def create_monster(self, x):
        return Tickler(x)


class BorrowerFactory(MonsterFactory):
    def create_monster(self, x):
        return Borrower(x)