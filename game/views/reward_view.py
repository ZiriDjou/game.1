import math
import pygame


class RewardView:
    def __init__(self, outer_color=(230, 190, 90), inner_color=(255, 235, 170)):
        self.outer_color = outer_color
        self.inner_color = inner_color
        self.glow = pygame.Surface((56, 56), pygame.SRCALPHA)
        pygame.draw.circle(self.glow, (*outer_color, 70), (28, 28), 26)

    def draw(self, screen, camera, reward):
        rect = camera.apply(reward.rect)
        bob = int(4 * math.sin(reward.anim_time * 0.1))
        center = (rect.centerx, rect.centery + bob)
        screen.blit(self.glow, self.glow.get_rect(center=center))
        pygame.draw.circle(screen, self.outer_color, center, 10)
        pygame.draw.circle(screen, self.inner_color, center, 5)