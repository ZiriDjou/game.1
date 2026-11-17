import pygame


class HUDView:
    def __init__(self):
        self.font = pygame.font.Font(None, 36)
        self.heart_full = self.make_heart(34, (210, 50, 80), True)
        self.heart_empty = self.make_heart(34, (65, 45, 70), False)

    def make_heart(self, size, color, shine):
        big = size * 4  # draw big, then shrink = smooth edges
        surf = pygame.Surface((big, big), pygame.SRCALPHA)
        r = int(big * 0.22)
        pygame.draw.circle(surf, color, (int(big * 0.3), int(big * 0.35)), r)
        pygame.draw.circle(surf, color, (int(big * 0.7), int(big * 0.35)), r)
        pygame.draw.polygon(surf, color, [
            (int(big * 0.09), int(big * 0.43)),
            (int(big * 0.91), int(big * 0.43)),
            (int(big * 0.5), int(big * 0.92)),
        ])
        if shine:
            pygame.draw.circle(surf, (255, 170, 185), (int(big * 0.28), int(big * 0.3)), int(big * 0.07))
        return pygame.transform.smoothscale(surf, (size, size))

    def draw(self, screen, player):
        for i in range(player.max_health):
            heart = self.heart_full if i < player.health else self.heart_empty
            screen.blit(heart, (20 + i * 40, 20))

        text = self.font.render("Score: " + str(player.score), True, (230, 190, 90))
        screen.blit(text, (20, 64))
        minutes_text = self.font.render("Minutes: " + str(player.minutes), True, (255, 235, 170))
        screen.blit(minutes_text, (20, 94))