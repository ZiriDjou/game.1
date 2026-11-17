import pygame


class MonsterView:
    def draw(self, screen, camera, monster):
        pygame.draw.rect(screen, (180, 40, 60), camera.apply(monster.rect))