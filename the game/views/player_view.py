import os
import pygame
from settings import ASSETS_DIR


FRAME_HEIGHT = 90
FRAMES_PER_STEP = 6   # bigger number = slower animation


class PlayerView:
    def __init__(self):
        self.theme_tint = None
        self.animations = {
            "idle": self.load_frames("idle"),
            "run": self.load_frames("run"),
            "jump": self.load_frames("jump"),
        }

        if not self.animations["idle"]:
            raise FileNotFoundError(
                "No idle frames found in " + os.path.join(ASSETS_DIR, "player")
                + " (expected idle_0.png, idle_1.png, ...)"
            )

    def set_theme_tint(self, tint):
        self.theme_tint = tint

    def load_frames(self, name):
        frames = []
        i = 0
        while True:
            path = os.path.join(ASSETS_DIR, "player", f"{name}_{i}.png")
            if not os.path.exists(path):
                break
            image = pygame.image.load(path).convert_alpha()
            width = int(image.get_width() * FRAME_HEIGHT / image.get_height())
            frames.append(pygame.transform.smoothscale(image, (width, FRAME_HEIGHT)))
            i += 1
        return frames

    def draw(self, screen, camera, player):
        if player.invincible_timer % 6 >= 3:  # blinking feature
            return

        frames = self.animations[player.state] or self.animations["idle"]
        image = frames[(player.anim_time // FRAMES_PER_STEP) % len(frames)]
        if player.facing == -1:
            image = pygame.transform.flip(image, True, False)
        if self.theme_tint is not None:
            image = image.copy()
            image.fill((*self.theme_tint, 255), special_flags=pygame.BLEND_RGBA_MULT)

        hitbox = camera.apply(player.rect)
        screen.blit(image, image.get_rect(midbottom=hitbox.midbottom))