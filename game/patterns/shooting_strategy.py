"""
TP 6 Homework - Pattern 1: Strategy Pattern (Shooting Methods)
Allows changing the player's shooting behavior at runtime without modifying Player logic:
- SingleShotStrategy
- BurstFireStrategy
- RapidFireStrategy
- CircularFireStrategy
"""

import math
from abc import ABC, abstractmethod
from models.projectile import Projectile
from settings import BULLET_SPEED, SHOOT_COOLDOWN


class ShootingStrategy(ABC):
    name: str = "Base"
    cooldown: int = SHOOT_COOLDOWN
    ammo_cost: int = 1

    @abstractmethod
    def shoot(self, player) -> list:
        """Return a list of Projectile instances spawned from the player."""
        pass

    @staticmethod
    def _muzzle_position(player) -> tuple:
        x = player.rect.right if player.facing == 1 else player.rect.left
        y = player.rect.centery - 10
        return x, y


class SingleShotStrategy(ShootingStrategy):
    """Fires a single standard horizontal projectile."""

    name = "Single"
    cooldown = SHOOT_COOLDOWN
    ammo_cost = 1

    def shoot(self, player) -> list:
        x, y = self._muzzle_position(player)
        return [Projectile(x, y, player.facing)]


class BurstFireStrategy(ShootingStrategy):
    """Fires a 3-shot burst in a tight fan spread."""

    name = "Burst"
    cooldown = int(SHOOT_COOLDOWN * 1.8)
    ammo_cost = 3

    def shoot(self, player) -> list:
        x, y = self._muzzle_position(player)
        angles_deg = (-10, 0, 10)
        bullets = []
        for idx, deg in enumerate(angles_deg):
            rad = math.radians(deg)
            vx = math.cos(rad) * BULLET_SPEED * player.facing
            vy = math.sin(rad) * BULLET_SPEED
            offset_x = idx * 8 * player.facing
            bullets.append(Projectile(x + offset_x, y, player.facing, vx=vx, vy=vy))
        return bullets


class RapidFireStrategy(ShootingStrategy):
    """Fires faster projectiles with a very short cooldown."""

    name = "Rapid"
    cooldown = max(3, SHOOT_COOLDOWN // 3)
    ammo_cost = 1

    def shoot(self, player) -> list:
        x, y = self._muzzle_position(player)
        vx = BULLET_SPEED * 1.35 * player.facing
        return [Projectile(x, y, player.facing, vx=vx, vy=0)]


class CircularFireStrategy(ShootingStrategy):
    """Fires 8 projectiles in a full 360-degree ring around the player."""

    name = "Circular"
    cooldown = SHOOT_COOLDOWN * 2
    ammo_cost = 4

    def shoot(self, player) -> list:
        cx, cy = player.rect.centerx, player.rect.centery - 6
        bullets = []
        num_bullets = 8
        for i in range(num_bullets):
            angle = (2 * math.pi * i) / num_bullets
            vx = math.cos(angle) * BULLET_SPEED
            vy = math.sin(angle) * BULLET_SPEED
            direction = 1 if vx >= 0 else -1
            bullets.append(Projectile(cx, cy, direction, vx=vx, vy=vy))
        return bullets


ALL_SHOOTING_STRATEGIES = [
    SingleShotStrategy,
    BurstFireStrategy,
    RapidFireStrategy,
    CircularFireStrategy,
]
