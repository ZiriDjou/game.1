import pygame


class PlayerView:
    def __init__(self):
        self.image_right = self.make_character(50, 80)
        self.image_left = pygame.transform.flip(self.image_right, True, False)

    def make_character(self, w, h):
        s = 4  # draw at 4x size, then shrink = smooth edges
        surf = pygame.Surface((w * s, h * s), pygame.SRCALPHA)
        cloak, shade, skin, gold = (70, 55, 110), (48, 36, 85), (225, 200, 180), (230, 190, 90)

        pygame.draw.polygon(surf, cloak, [(70, 120), (130, 120), (180, 310), (20, 310)])
        pygame.draw.polygon(surf, shade, [(100, 130), (130, 120), (180, 310), (100, 310)])
        pygame.draw.circle(surf, cloak, (100, 76), 56)          # hood
        pygame.draw.circle(surf, skin, (114, 86), 36)           # face
        pygame.draw.circle(surf, (30, 20, 50), (126, 82), 5)    # eye
        pygame.draw.line(surf, gold, (100, 125), (125, 180), 4) # chain
        pygame.draw.circle(surf, gold, (125, 192), 18)          # pocket watch
        pygame.draw.circle(surf, (255, 235, 170), (125, 192), 10)

        return pygame.transform.smoothscale(surf, (w, h))

    def draw(self, screen, camera, player):
        if player.invincible_timer % 6 >= 3:  # blink while invincible
            return
        image = self.image_right if player.facing == 1 else self.image_left
        screen.blit(image, camera.apply(player.rect))