import pygame


class PlayerView:
    def draw(self, screen, camera, player):
        pygame.draw.rect(screen, (230, 190, 90), camera.apply(player.rect))