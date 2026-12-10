import os
import pygame

from settings import ASSETS_DIR

FRAME_HEIGHT = 90
FRAMES_PER_STEP = 8
PLACEHOLDER_COLORS = {
    "tickler": (230, 120, 60),
    "borrower": (120, 60, 180),
}
DEFAULT_COLOR = (180, 40, 60)


class MonsterView:
    def __init__(self, placeholder_colors=None, tint=None):
        self.cache = {}  # (kind, state) -> list of frames
        self.placeholder_colors = {**PLACEHOLDER_COLORS, **(placeholder_colors or {})}
        self.tint = tint

    def frames_for(self, kind, state):
        key = (kind, state)
        if key not in self.cache:
            frames = []
            i = 0

            while True:
                path = os.path.join(ASSETS_DIR, "monsters", f"{kind}_{state}_{i}.png")
                if not os.path.exists(path):
                    break
                image = pygame.image.load(path).convert_alpha()
                width = int(image.get_width() * FRAME_HEIGHT / image.get_height())
                frames.append(pygame.transform.smoothscale(image, (width, FRAME_HEIGHT)))
                i += 1
            self.cache[key] = frames
        return self.cache[key]

    def draw(self, screen, camera, monster):
        rect = camera.apply(monster.rect)
        frames = self.frames_for(monster.kind, monster.state)
        if frames:
            image = frames[(monster.anim_time // FRAMES_PER_STEP) % len(frames)]
            if monster.direction == -1:
                image = pygame.transform.flip(image, True, False)
            if self.tint is not None:
                image = image.copy()
                image.fill((*self.tint, 255), special_flags=pygame.BLEND_RGBA_MULT)
            screen.blit(image, image.get_rect(midbottom=rect.midbottom))
        else:
            self.draw_placeholder(screen, rect, monster)

    def draw_placeholder(self, screen, rect, monster):
        color = self.placeholder_colors.get(monster.kind, DEFAULT_COLOR)
        if monster.state == "hurt":
            color = (255, 255, 255)
        bob = 0
        if monster.state == "walk" and (monster.anim_time // FRAMES_PER_STEP) % 2 == 1:
            bob = 4
        pygame.draw.rect(screen, color, rect.move(0, -bob))