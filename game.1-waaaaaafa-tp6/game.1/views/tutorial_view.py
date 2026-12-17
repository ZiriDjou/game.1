import pygame

from settings import SCREEN_WIDTH


class TutorialView:
    def __init__(self):
        self.title_font = pygame.font.Font(None, 38)
        self.body_font = pygame.font.Font(None, 30)
        self.hint_font = pygame.font.Font(None, 24)

    @staticmethod
    def wrap_text(text, font, max_width):
        lines = []
        current_line = ""
        for word in text.split():
            candidate = word if not current_line else current_line + " " + word
            if font.size(candidate)[0] <= max_width:
                current_line = candidate
            else:
                lines.append(current_line)
                current_line = word
        if current_line:
            lines.append(current_line)
        return lines

    def draw(self, screen, step, step_index, step_count):
        panel = pygame.Rect(40, 112, SCREEN_WIDTH - 80, 170)
        shade = pygame.Surface(panel.size, pygame.SRCALPHA)
        shade.fill((12, 10, 28, 235))
        screen.blit(shade, panel.topleft)
        pygame.draw.rect(screen, (230, 190, 90), panel, 2, border_radius=8)

        title = self.title_font.render(step["title"], True, (255, 235, 190))
        screen.blit(title, (panel.left + 24, panel.top + 18))

        for line_index, line in enumerate(
            self.wrap_text(step["instruction"], self.body_font, panel.width - 48)
        ):
            instruction = self.body_font.render(line, True, (232, 224, 238))
            screen.blit(instruction, (panel.left + 24, panel.top + 68 + line_index * 34))

        progress = self.hint_font.render(
            str(step_index + 1) + " / " + str(step_count) + "    ENTER: continue",
            True,
            (230, 190, 90),
        )
        screen.blit(progress, progress.get_rect(bottomright=(panel.right - 22, panel.bottom - 15)))
