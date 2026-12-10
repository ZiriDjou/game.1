"""
TP 6 Homework - Pattern 2: Observer Pattern (Reacting to Shooting Events)
Notifies independent game subsystems whenever the player fires a weapon:
- SoundSystemObserver: plays theme-aware shooting sound effects
- AmmoSystemObserver: tracks magazine ammo and handles reloading
- InfoPanelObserver: records shot telemetry for the HUD info panel
"""

import array
import math
from abc import ABC, abstractmethod
import pygame


class ShootingObserver(ABC):
    @abstractmethod
    def on_shoot(self, event_data: dict) -> None:
        pass


class ShootingEventSubject:
    """Subject that manages observers and broadcasts shooting events."""

    def __init__(self):
        self._observers: list[ShootingObserver] = []

    def attach(self, observer: ShootingObserver) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer: ShootingObserver) -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, event_data: dict) -> None:
        for observer in self._observers:
            observer.on_shoot(event_data)


class SoundSystemObserver(ShootingObserver):
    """Plays a synthesized retro laser/shot sound on every shooting event."""

    def __init__(self, base_freq: float = 520.0):
        self.base_freq = base_freq
        self.enabled = False
        self._sounds = {}
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=512)
            self.enabled = True
        except Exception:
            # Gracefully stay silent on headless systems without audio hardware
            self.enabled = False

    def set_theme_pitch(self, base_freq: float) -> None:
        self.base_freq = base_freq
        self._sounds.clear()

    def _get_sound(self, strategy_name: str):
        if not self.enabled:
            return None
        if strategy_name in self._sounds:
            return self._sounds[strategy_name]

        multipliers = {
            "Single": 1.0,
            "Burst": 1.2,
            "Rapid": 1.45,
            "Circular": 0.75,
        }
        freq = self.base_freq * multipliers.get(strategy_name, 1.0)
        sample_rate = 22050
        duration = 0.08
        n_samples = int(sample_rate * duration)
        buf = array.array("h")
        for i in range(n_samples):
            t = i / sample_rate
            decay = 1.0 - (i / n_samples)
            val = int(6000 * decay * math.sin(2.0 * math.pi * freq * t * (1.0 - 0.35 * (i / n_samples))))
            buf.append(val)
        try:
            snd = pygame.mixer.Sound(buffer=buf)
            self._sounds[strategy_name] = snd
            return snd
        except Exception:
            return None

    def on_shoot(self, event_data: dict) -> None:
        snd = self._get_sound(event_data.get("strategy", "Single"))
        if snd is not None:
            try:
                snd.play()
            except Exception:
                pass


class AmmoSystemObserver(ShootingObserver):
    """Tracks ammunition consumption and reload timers."""

    def __init__(self, max_ammo: int = 30, reload_frames: int = 90):
        self.max_ammo = max_ammo
        self.ammo = max_ammo
        self.reload_frames = reload_frames
        self.reload_timer = 0

    def can_shoot(self, cost: int = 1) -> bool:
        return self.reload_timer == 0 and self.ammo >= cost

    def start_reload(self) -> None:
        if self.reload_timer == 0 and self.ammo < self.max_ammo:
            self.reload_timer = self.reload_frames

    def update(self) -> None:
        if self.reload_timer > 0:
            self.reload_timer -= 1
            if self.reload_timer == 0:
                self.ammo = self.max_ammo

    def reset(self) -> None:
        self.ammo = self.max_ammo
        self.reload_timer = 0

    def on_shoot(self, event_data: dict) -> None:
        cost = event_data.get("ammo_cost", 1)
        self.ammo = max(0, self.ammo - cost)
        if self.ammo == 0:
            self.start_reload()


class InfoPanelObserver(ShootingObserver):
    """Maintains shooting telemetry displayed by the HUD info panel."""

    def __init__(self):
        self.total_shots = 0
        self.last_strategy = "Single"
        self.last_bullets_spawned = 0
        self.status_message = ""
        self.message_timer = 0

    def reset(self) -> None:
        self.total_shots = 0
        self.last_bullets_spawned = 0
        self.status_message = ""
        self.message_timer = 0

    def update(self) -> None:
        if self.message_timer > 0:
            self.message_timer -= 1
            if self.message_timer == 0:
                self.status_message = ""

    def on_shoot(self, event_data: dict) -> None:
        self.total_shots += 1
        self.last_strategy = event_data.get("strategy", "Single")
        self.last_bullets_spawned = event_data.get("bullet_count", 1)
        self.status_message = f"Fired {self.last_strategy} ({self.last_bullets_spawned}x)"
        self.message_timer = 90
