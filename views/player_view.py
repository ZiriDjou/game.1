import os
import pygame
from settings import ASSETS_DIR


FRAME_HEIGHT = 90
FRAMES_PER_STEP = 6   # bigger number = slower animation


class PlayerView:
    def __init__(self):
        self.animations = {
            "idle": self.load_frames("idle"),
            "run": self.load_frames("run"),
            "jump": self.load_frames("jump"),
        }

        if not self.animations["idle"]:   #Before, if the idle images were missing, the game would start and then crash later with a confusing ZeroDivisionError inside the drawing code. Now it stops immediately and tells you exactly what’s wrong and where it looked. In my test it printed: “No idle frames found in .../assets/player (expected idle_0.png, idle_1.png, ...)”. This is called failing early with a clear message.
            raise FileNotFoundError(
                "No idle frames found in " + os.path.join(ASSETS_DIR, "player")
                + " (expected idle_0.png, idle_1.png, ...)"
            )

    def load_frames(self, name): # It does the same job as before (load idle_0, idle_1, ... until one is missing). The only difference is os.path.join, which glues the folder names together correctly on any computer.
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
        if player.invincible_timer % 6 >= 3:  # blink while invincible
            return

        frames = self.animations[player.state] or self.animations["idle"]
        image = frames[(player.anim_time // FRAMES_PER_STEP) % len(frames)]
        if player.facing == -1:
            image = pygame.transform.flip(image, True, False)

        hitbox = camera.apply(player.rect)
        screen.blit(image, image.get_rect(midbottom=hitbox.midbottom))