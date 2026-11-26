import pygame


class ProjectileView:
    def draw(self, screen, camera, projectile):
        rect = camera.apply(projectile.rect)
        pygame.draw.ellipse(screen, (255, 235, 170), rect)
        pygame.draw.ellipse(screen, (230, 190, 90), rect, 2)