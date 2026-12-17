import random

import pygame

from settings import SCREEN_HEIGHT, SCREEN_WIDTH


class MenuView:
    def __init__(self, background_view=None, camera=None):
        self.background_view = background_view
        self.camera = camera
        self.eyebrow_font = pygame.font.Font(None, 25)
        self.title_font = pygame.font.Font(None, 72)
        self.subtitle_font = pygame.font.Font(None, 34)
        self.body_font = pygame.font.Font(None, 32)
        self.button_font = pygame.font.Font(None, 32)
        self.time_font = pygame.font.Font(None, 64)
        self.time_caption_font = pygame.font.Font(None, 24)

        self.play_rect = pygame.Rect(82, 485, 290, 58)
        self.exit_rect = pygame.Rect(82, 558, 290, 50)
        self.continue_rect = self.play_rect

        shade = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        for x in range(SCREEN_WIDTH):
            alpha = max(0, int(160 * (1 - x / 780)))
            if alpha:
                pygame.draw.line(shade, (8, 7, 22, alpha), (x, 0), (x, SCREEN_HEIGHT))
        self.shade = shade

        rng = random.Random(11)
        self.particles = [
            (rng.randint(35, 1240), rng.randint(55, 585), rng.choice((1, 1, 2)))
            for _ in range(20)
        ]

    def draw_background(self, screen):
        if self.background_view is not None and self.camera is not None:
            self.background_view.draw(screen, self.camera)
        else:
            screen.fill((12, 8, 28))

        screen.blit(self.shade, (0, 0))
        for index, (x, y, radius) in enumerate(self.particles):
            color = (230, 190, 90) if index in (3, 11, 17) else (175, 160, 205)
            pygame.draw.circle(screen, color, (x, y), radius)

    def draw_primary_button(self, screen, rect, text):
        hovered = rect.collidepoint(pygame.mouse.get_pos())
        fill = (255, 218, 125) if hovered else (230, 190, 90)
        pygame.draw.rect(screen, (12, 10, 28), rect.move(0, 4), border_radius=5)
        pygame.draw.rect(screen, fill, rect, border_radius=5)

        label = self.button_font.render(text, True, (28, 22, 48))
        screen.blit(label, label.get_rect(midleft=(rect.left + 23, rect.centery)))
        arrow_x = rect.right - 28
        pygame.draw.line(screen, (80, 60, 35), (arrow_x - 8, rect.centery), (arrow_x + 2, rect.centery), 2)
        pygame.draw.line(screen, (80, 60, 35), (arrow_x - 2, rect.centery - 6), (arrow_x + 4, rect.centery), 2)
        pygame.draw.line(screen, (80, 60, 35), (arrow_x - 2, rect.centery + 6), (arrow_x + 4, rect.centery), 2)

    def draw_secondary_button(self, screen, rect, text):
        hovered = rect.collidepoint(pygame.mouse.get_pos())
        color = (255, 235, 190) if hovered else (205, 195, 220)
        pygame.draw.line(screen, (105, 88, 132), (rect.left, rect.bottom), (rect.right, rect.bottom), 1)
        label = self.button_font.render(text, True, color)
        screen.blit(label, label.get_rect(midleft=(rect.left + 18, rect.centery)))

    def draw_brand(self, screen):
        eyebrow = self.eyebrow_font.render("A STORY OF TIME, HELD STILL", True, (190, 170, 220))
        screen.blit(eyebrow, (84, 105))

        first = self.title_font.render("THE DAY THAT", True, (255, 242, 205))
        second = self.title_font.render("NEVER ENDED", True, (255, 242, 205))
        screen.blit(first, (80, 143))
        screen.blit(second, (80, 202))

        pygame.draw.line(screen, (230, 190, 90), (84, 276), (370, 276), 2)
        subtitle = self.subtitle_font.render("LOST MINUTES", True, (230, 190, 90))
        screen.blit(subtitle, (84, 292))

    def draw_time_marker(self, screen):
        x, y = 910, 425
        pygame.draw.line(screen, (230, 190, 90), (x, y), (x + 190, y), 2)
        time_text = self.time_font.render("11:59", True, (255, 235, 190))
        screen.blit(time_text, (x, y + 15))

        pm = self.time_caption_font.render("PM", True, (230, 190, 90))
        screen.blit(pm, (x + 157, y + 49))

        caption = self.time_caption_font.render("THE MOMENT EVERYTHING STOPPED", True, (190, 170, 220))
        screen.blit(caption, (x, y + 91))
        pygame.draw.circle(screen, (230, 190, 90), (x + 194, y), 4)

    def action_at(self, position):
        if self.play_rect.collidepoint(position):
            return "play"
        if self.exit_rect.collidepoint(position):
            return "exit"
        return None

    def story_action_at(self, position):
        if self.continue_rect.collidepoint(position):
            return "continue"
        return None

    def draw_menu(self, screen):
        self.draw_background(screen)
        self.draw_brand(screen)

        tagline = self.body_font.render("One last night. One missing minute.", True, (220, 210, 230))
        screen.blit(tagline, (84, 357))

        self.draw_primary_button(screen, self.play_rect, "PLAY")
        self.draw_secondary_button(screen, self.exit_rect, "EXIT")
        self.draw_time_marker(screen)

    def wrap_text(self, text, max_width):
        lines = []
        current_line = ""

        for word in text.split():
            candidate = word if not current_line else current_line + " " + word
            if self.body_font.size(candidate)[0] <= max_width:
                current_line = candidate
            else:
                lines.append(current_line)
                current_line = word

        if current_line:
            lines.append(current_line)
        return lines

    def draw_story(self, screen):
        self.draw_background(screen)

        eyebrow = self.eyebrow_font.render("BEFORE THE FIRST SHOT", True, (190, 170, 220))
        screen.blit(eyebrow, (84, 105))

        title = self.title_font.render("At 11:59 PM,", True, (255, 242, 205))
        title_two = self.title_font.render("time stopped.", True, (255, 242, 205))
        screen.blit(title, (80, 143))
        screen.blit(title_two, (80, 202))
        pygame.draw.line(screen, (230, 190, 90), (84, 276), (370, 276), 2)

        story = (
            "Time has frozen across the world. Ava is the only child still able to move. "
            "With her strange pocket watch, she must explore the frozen town and collect "
            "Lost Minutes."
        )
        for index, line in enumerate(self.wrap_text(story, 590)):
            rendered_line = self.body_font.render(line, True, (232, 224, 238))
            screen.blit(rendered_line, (84, 307 + index * 39))

        self.draw_primary_button(screen, self.continue_rect, "CONTINUE")
        self.draw_time_marker(screen)
