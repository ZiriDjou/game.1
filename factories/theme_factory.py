from views.background_view import BackgroundView
from views.monster_view import MonsterView


class ThemeFactory:
    """Abstract factory: creates a whole FAMILY of matching objects for a level."""
    def create_background_view(self):
        raise NotImplementedError

    def create_monster_view(self):
        raise NotImplementedError


class FrozenTownTheme(ThemeFactory):
    def create_background_view(self):
        return BackgroundView()

    def create_monster_view(self):
        return MonsterView()