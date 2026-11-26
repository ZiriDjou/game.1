import pygame
from settings import BULLET_SPEED, BULLET_LIFETIME, BULLET_DAMAGE


class Projectile:
    def __init__(self, x, y, direction):
        self.rect = pygame.Rect(0, 0, 18, 8)
        self.rect.center = (x, y)
        self.direction = direction  # 1 = right, -1 = left
        self.speed = BULLET_SPEED
        self.damage = BULLET_DAMAGE
        self.lifetime = BULLET_LIFETIME

    def update(self):
        self.rect.x += self.speed * self.direction
        self.lifetime -= 1

    def is_alive(self):
        return self.lifetime > 0

    def destroy(self):
        self.lifetime = 0