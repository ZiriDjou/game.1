import random
import pygame
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, LEVEL_WIDTH, GROUND_Y


DEFAULT_PALETTE = {
    "sky_top": (12, 8, 28),
    "sky_bottom": (75, 48, 115),
    "stars": (200, 200, 235),
    "moon_glow": (200, 200, 255),
    "moon": (235, 235, 255),
    "hills": (45, 35, 80),
    "buildings": (28, 22, 52),
    "windows": (150, 120, 60),
    "fog": (150, 140, 200),
    "ground": (40, 32, 62),
    "ground_line": (95, 80, 135),
}


class BackgroundView:
    def __init__(self, palette=None):
        self.palette = {**DEFAULT_PALETTE, **(palette or {})}
        self.sky = self.make_sky()
        self.far = self.make_hills(0.2)
        self.near = self.make_buildings(0.5)
        self.fog = self.make_fog()
        self.layers = [(self.far, 0.2), (self.near, 0.5)]

    def layer_width(self, factor):
        return int(SCREEN_WIDTH + (LEVEL_WIDTH - SCREEN_WIDTH) * factor)

    def make_sky(self):
        surf = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        top, bottom = self.palette["sky_top"], self.palette["sky_bottom"]
        for y in range(SCREEN_HEIGHT):
            t = y / SCREEN_HEIGHT
            color = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
            pygame.draw.line(surf, color, (0, y), (SCREEN_WIDTH, y))

        rng = random.Random(5)
        for _ in range(70):
            pos = (rng.randint(0, SCREEN_WIDTH), rng.randint(0, 350))
            pygame.draw.circle(surf, self.palette["stars"], pos, rng.randint(1, 2))

        glow = pygame.Surface((300, 300), pygame.SRCALPHA)
        gr, gg, gb = self.palette["moon_glow"]
        for r in range(140, 40, -10):
            pygame.draw.circle(glow, (gr, gg, gb, int(60 * (1 - r / 140)) + 4), (150, 150), r)
        surf.blit(glow, (SCREEN_WIDTH - 330, 20))
        pygame.draw.circle(surf, self.palette["moon"], (SCREEN_WIDTH - 180, 170), 38)
        return surf

    def make_hills(self, factor):
        width = self.layer_width(factor)
        surf = pygame.Surface((width, SCREEN_HEIGHT), pygame.SRCALPHA)
        rng = random.Random(1)
        points = [(x, 400 - rng.randint(0, 170)) for x in range(0, width + 80, 80)]
        points += [(width + 80, SCREEN_HEIGHT), (0, SCREEN_HEIGHT)]
        pygame.draw.polygon(surf, self.palette["hills"], points)
        return surf

    def make_buildings(self, factor):
        width = self.layer_width(factor)
        surf = pygame.Surface((width, SCREEN_HEIGHT), pygame.SRCALPHA)
        rng = random.Random(2)
        x = 0
        while x < width:
            w = rng.randint(60, 140)
            h = rng.randint(120, 320)
            top = GROUND_Y - h
            pygame.draw.rect(surf, self.palette["buildings"], (x, top, w, h + 100))
            for wy in range(top + 20, GROUND_Y - 20, 40):
                for wx in range(x + 15, x + w - 25, 30):
                    if rng.random() < 0.15:
                        pygame.draw.rect(surf, self.palette["windows"], (wx, wy, 12, 18))
            x += w + rng.randint(10, 50)
        return surf

    def make_fog(self):
        surf = pygame.Surface((SCREEN_WIDTH, 160), pygame.SRCALPHA)
        fr, fg, fb = self.palette["fog"]
        for y in range(160):
            pygame.draw.line(surf, (fr, fg, fb, int(70 * y / 160)), (0, y), (SCREEN_WIDTH, y))
        return surf

    def draw(self, screen, camera):
        screen.blit(self.sky, (0, 0))
        for layer, factor in self.layers:
            screen.blit(layer, (-camera.offset_x * factor, 0))
        screen.blit(self.fog, (0, GROUND_Y - 160))

        ground = camera.apply(pygame.Rect(0, GROUND_Y, LEVEL_WIDTH, 100))
        pygame.draw.rect(screen, self.palette["ground"], ground)
        pygame.draw.rect(screen, self.palette["ground_line"], (ground.x, ground.y, ground.width, 4))