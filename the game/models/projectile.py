import pygame
from settings import BULLET_SPEED, BULLET_LIFETIME, BULLET_DAMAGE


class Projectile:
    def __init__(self, x, y, direction, vx=None, vy=0.0):
        self.rect = pygame.Rect(0, 0, 18, 8)
        self.rect.center = (int(x), int(y))
        self.direction = direction  # 1 = right, -1 = left
        self.speed = BULLET_SPEED
        self.vx = float(vx) if vx is not None else float(self.speed * self.direction)
        self.vy = float(vy)
        self._fx = float(self.rect.x)
        self._fy = float(self.rect.y)
        self.damage = BULLET_DAMAGE
        self.lifetime = BULLET_LIFETIME

    def update(self):
        self._fx += self.vx
        self._fy += self.vy
        self.rect.x = int(round(self._fx))
        self.rect.y = int(round(self._fy))
        self.lifetime -= 1

    def is_alive(self):
        return self.lifetime > 0

    def destroy(self):
        self.lifetime = 0