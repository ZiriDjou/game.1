import pygame


class ObstacleView:
    def draw(self, screen, camera, obstacle):
        rect = camera.apply(obstacle.rect)
        pygame.draw.rect(screen, (62, 52, 92), rect)
        pygame.draw.rect(screen, (110, 98, 150), (rect.x, rect.y, rect.width, 5))
        pygame.draw.rect(screen, (35, 28, 58), rect, 3)