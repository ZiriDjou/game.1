from abc import ABC, abstractmethod
from models.monsters import Tickler, Borrower


class MonsterFactory(ABC):
    """Creator: every factory must be able to create a monster."""

    @abstractmethod
    def create_monster(self, x):
        pass


class TicklerFactory(MonsterFactory):
    def create_monster(self, x):
        return Tickler(x)


class BorrowerFactory(MonsterFactory):
    def create_monster(self, x):
        return Borrower(x)