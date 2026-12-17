from abc import ABC, abstractmethod
from views.background_view import BackgroundView
from views.monster_view import MonsterView


class ThemeFactory(ABC):
    """Abstract factory: creates a whole FAMILY of matching objects for a level."""

    @abstractmethod
    def create_background_view(self):
        pass

    @abstractmethod
    def create_monster_view(self):
        pass
class FrozenTownTheme(ThemeFactory):
    def create_background_view(self):
        return BackgroundView()

    def create_monster_view(self):
        return MonsterView()   # i should add more themes