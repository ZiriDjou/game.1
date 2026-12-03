import pygame

from settings import GROUND_Y


class ExitDoor:
    def __init__(self, x, width, height):
        self.rect = pygame.Rect(x, GROUND_Y - height, width, height)
        self.unlocked = False

    def update_lock(self, minutes, required_minutes):
        if minutes >= required_minutes:
            self.unlocked = True

    def is_near(self, player_rect):
        return self.rect.inflate(120, 60).colliderect(player_rect)
