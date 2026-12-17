import pygame
from settings import SCREEN_WIDTH, SCREEN_HEIGHT


class GameOverView:
    def __init__(self):
        self.big_font = pygame.font.Font(None, 96)
        self.small_font = pygame.font.Font(None, 40)

    def draw(self, screen):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(160)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        title = self.big_font.render("GAME OVER", True, (200, 50, 70))
        hint = self.small_font.render("Press R to restart", True, (230, 190, 90))
        screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30)))
        screen.blit(hint, hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40)))