import os
import pygame

FRAME_HEIGHT = 90      # on-screen height of the character
FRAMES_PER_STEP = 6    # bigger number = slower animation


class PlayerView:
    def __init__(self):
        self.animations = {
            "idle": self.load_frames("idle"),
            "run": self.load_frames("run"),
            "jump": self.load_frames("jump"),
        }
        self.current = "idle"
        self.tick = 0

    def load_frames(self, name):
        frames = []
        i = 0
        while os.path.exists(f"assets/player/{name}_{i}.png"):
            image = pygame.image.load(f"assets/player/{name}_{i}.png").convert_alpha()
            width = int(image.get_width() * FRAME_HEIGHT / image.get_height())
            frames.append(pygame.transform.smoothscale(image, (width, FRAME_HEIGHT)))
            i += 1
        return frames

    def choose_animation(self, player):
        if not player.on_ground:
            name = "jump"
        elif player.is_moving:
            name = "run"
        else:
            name = "idle"
        if not self.animations[name]:  # no frames for it, fall back to idle
            name = "idle"
        return name

    def draw(self, screen, camera, player):
        if player.invincible_timer % 6 >= 3:  # blink while invincible
            return

        name = self.choose_animation(player)
        if name != self.current:
            self.current = name
            self.tick = 0
        self.tick += 1

        frames = self.animations[self.current]
        image = frames[(self.tick // FRAMES_PER_STEP) % len(frames)]
        if player.facing == -1:
            image = pygame.transform.flip(image, True, False)

        hitbox = camera.apply(player.rect)
        screen.blit(image, image.get_rect(midbottom=hitbox.midbottom))