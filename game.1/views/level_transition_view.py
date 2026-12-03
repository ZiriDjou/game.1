import pygame

from settings import SCREEN_HEIGHT, SCREEN_WIDTH


class LevelTransitionView:
    def __init__(self):
        self.story_font = pygame.font.Font(None, 34)
        self.title_font = pygame.font.Font(None, 52)
        self.level_font = pygame.font.Font(None, 32)

    def draw(self, screen, frame, duration, target_level):
        fade = min(1.0, frame / 24, max(0.0, (duration - frame) / 24))

        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((8, 7, 22, int(232 * fade)))
        screen.blit(overlay, (0, 0))

        text_alpha = int(255 * min(1.0, frame / 18, max(0.0, (duration - frame) / 18)))
        self._draw_centered(
            screen,
            self.story_font,
            "You have recovered enough Lost Minutes...",
            (220, 210, 230),
            SCREEN_HEIGHT // 2 - 68,
            text_alpha,
        )
        self._draw_centered(
            screen,
            self.title_font,
            "THE TIMELINE IS MOVING AGAIN",
            (255, 235, 170),
            SCREEN_HEIGHT // 2,
            text_alpha,
        )
        rule = pygame.Surface((380, 2), pygame.SRCALPHA)
        rule.fill((230, 190, 90, text_alpha))
        screen.blit(
            rule,
            (SCREEN_WIDTH // 2 - 190, SCREEN_HEIGHT // 2 + 42),
        )
        level_name = target_level.replace("_", " ").upper()
        self._draw_centered(
            screen,
            self.level_font,
            "ENTERING " + level_name,
            (230, 190, 90),
            SCREEN_HEIGHT // 2 + 82,
            text_alpha,
        )

    @staticmethod
    def _draw_centered(screen, font, text, color, y, alpha):
        label = font.render(text, True, color)
        label.set_alpha(alpha)
        screen.blit(label, label.get_rect(center=(SCREEN_WIDTH // 2, y)))
