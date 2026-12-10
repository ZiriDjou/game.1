import pygame


class Reward:
    """A Lost Minutes pickup dropped by a defeated monster."""

    def __init__(self, x, y, value):
        self.rect = pygame.Rect(0, 0, 24, 24)
        self.rect.center = (x, y)
        self.value = value
        self.collected = False
        self.anim_time = 0

    def update(self):
        self.anim_time += 1

    def is_alive(self):
        return not self.collected

    def collect(self):
        self.collected = True