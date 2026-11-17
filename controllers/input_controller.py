import pygame


class InputController:
    def get_move_direction(self):
        keys = pygame.key.get_pressed()
        direction = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            direction -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            direction += 1
        return direction

    def is_jump_held(self):
        keys = pygame.key.get_pressed()
        return keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]