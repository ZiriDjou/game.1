from abc import ABC, abstractmethod
from views.background_view import BackgroundView
from views.monster_view import MonsterView
from views.projectile_view import ProjectileView
from views.reward_view import RewardView


class ThemeFactory(ABC):
    """Abstract factory: creates a whole FAMILY of matching objects for a level."""

    name: str = "Theme"
    player_tint = None
    sound_base_freq: float = 520.0

    @abstractmethod
    def create_background_view(self):
        pass

    @abstractmethod
    def create_monster_view(self):
        pass

    @abstractmethod
    def create_projectile_view(self):
        pass

    @abstractmethod
    def create_reward_view(self):
        pass


class FrozenTownTheme(ThemeFactory):
    name = "Frozen Town"
    player_tint = None
    sound_base_freq = 520.0

    def create_background_view(self):
        return BackgroundView()

    def create_monster_view(self):
        return MonsterView()

    def create_projectile_view(self):
        return ProjectileView(fill_color=(255, 235, 170), border_color=(230, 190, 90))

    def create_reward_view(self):
        return RewardView(outer_color=(230, 190, 90), inner_color=(255, 235, 170))


class CrimsonDuskTheme(ThemeFactory):
    name = "Crimson Dusk"
    player_tint = (255, 220, 210)
    sound_base_freq = 420.0

    def create_background_view(self):
        return BackgroundView(
            palette={
                "sky_top": (32, 10, 18),
                "sky_bottom": (145, 58, 45),
                "stars": (255, 215, 190),
                "moon_glow": (255, 160, 120),
                "moon": (255, 215, 185),
                "hills": (85, 32, 38),
                "buildings": (48, 18, 26),
                "windows": (255, 175, 80),
                "fog": (210, 115, 95),
                "ground": (56, 24, 30),
                "ground_line": (175, 85, 70),
            }
        )

    def create_monster_view(self):
        return MonsterView(
            placeholder_colors={"tickler": (255, 95, 60), "borrower": (195, 55, 85)},
            tint=(255, 200, 190),
        )

    def create_projectile_view(self):
        return ProjectileView(fill_color=(255, 140, 80), border_color=(255, 70, 50))

    def create_reward_view(self):
        return RewardView(outer_color=(255, 120, 70), inner_color=(255, 220, 140))


class EmeraldNightTheme(ThemeFactory):
    name = "Emerald Night"
    player_tint = (210, 255, 235)
    sound_base_freq = 640.0

    def create_background_view(self):
        return BackgroundView(
            palette={
                "sky_top": (6, 24, 26),
                "sky_bottom": (24, 96, 86),
                "stars": (190, 255, 235),
                "moon_glow": (140, 255, 220),
                "moon": (215, 255, 240),
                "hills": (18, 64, 60),
                "buildings": (12, 38, 40),
                "windows": (120, 235, 180),
                "fog": (95, 190, 165),
                "ground": (16, 46, 44),
                "ground_line": (75, 170, 145),
            }
        )

    def create_monster_view(self):
        return MonsterView(
            placeholder_colors={"tickler": (70, 220, 160), "borrower": (40, 150, 130)},
            tint=(195, 255, 230),
        )

    def create_projectile_view(self):
        return ProjectileView(fill_color=(140, 255, 215), border_color=(45, 200, 155))

    def create_reward_view(self):
        return RewardView(outer_color=(65, 215, 165), inner_color=(200, 255, 235))