import pygame


class ProjectileView:
    def __init__(self, fill_color=(255, 235, 170), border_color=(230, 190, 90)):
        self.fill_color = fill_color
        self.border_color = border_color

    def draw(self, screen, camera, projectile):
        rect = camera.apply(projectile.rect)
        pygame.draw.ellipse(screen, self.fill_color, rect)
        pygame.draw.ellipse(screen, self.border_color, rect, 2)