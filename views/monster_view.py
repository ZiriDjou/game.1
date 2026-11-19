import pygame


class MonsterView:
    def draw(self, screen, camera, monster):
        pygame.draw.rect(screen, monster.color, camera.apply(monster.rect))