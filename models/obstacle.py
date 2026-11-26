import pygame
from settings import GROUND_Y


class Obstacle:
    """A solid block that blocks the player, monsters and bullets."""

    def __init__(self, x, width, height):
        self.rect = pygame.Rect(x, GROUND_Y - height, width, height)

    def update(self):
        pass

    def is_alive(self):
        return True