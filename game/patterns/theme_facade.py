"""
TP 6 Homework - Pattern 4: Facade Pattern (Unified Game Theme Switcher)
Provides a single simplified interface to switch the entire game's Theme across
all visual and audio subsystems:
- BackgroundView
- PlayerView
- MonsterView
- ProjectileView
- RewardView
- SoundSystemObserver
- MenuView (background reference)
"""

from factories.theme_factory import (
    FrozenTownTheme,
    CrimsonDuskTheme,
    EmeraldNightTheme,
)


class ThemeFacade:
    """Unified Facade for changing the game's theme across all subsystems."""

    THEMES = {
        "frozen_town": FrozenTownTheme,
        "crimson_dusk": CrimsonDuskTheme,
        "emerald_night": EmeraldNightTheme,
    }

    def __init__(self, controller):
        self._controller = controller
        self._theme_order = list(self.THEMES.keys())
        self._current_index = 0
        self.current_theme_key = self._theme_order[0]
        self.current_theme_name = "Frozen Town"

    def apply_theme(self, theme_key: str) -> str:
        """Apply a complete theme to background, player, monsters, bullets, rewards, and sound."""
        if theme_key not in self.THEMES:
            raise ValueError(f"Unknown theme '{theme_key}'. Available: {self._theme_order}")

        self._current_index = self._theme_order.index(theme_key)
        self.current_theme_key = theme_key
        factory = self.THEMES[theme_key]()
        self.current_theme_name = factory.name

        # Coordinate all subsystems in one unified call
        self._controller.theme = factory
        self._controller.background_view = factory.create_background_view()
        self._controller.monster_view = factory.create_monster_view()
        self._controller.projectile_view = factory.create_projectile_view()
        self._controller.reward_view = factory.create_reward_view()

        if hasattr(self._controller, "hero_view") and self._controller.hero_view is not None:
            self._controller.hero_view.set_theme_tint(factory.player_tint)

        if hasattr(self._controller, "sound_observer") and self._controller.sound_observer is not None:
            self._controller.sound_observer.set_theme_pitch(factory.sound_base_freq)

        if hasattr(self._controller, "menu_view") and self._controller.menu_view is not None:
            self._controller.menu_view.background = self._controller.background_view

        return self.current_theme_name

    def next_theme(self) -> str:
        """Cycle to the next available theme."""
        next_idx = (self._current_index + 1) % len(self._theme_order)
        return self.apply_theme(self._theme_order[next_idx])
