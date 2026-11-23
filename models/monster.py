
import pygame
from settings import LEVEL_WIDTH, GROUND_Y, KNOCKBACK_SPEED, KNOCKBACK_FRAMES, MONSTER_PAUSE_FRAMES

class Monster:
    def __init__(self, x):
        self.rect = pygame.Rect(x, GROUND_Y - 50, 50, 50)
        self.speed = 2
        self.direction = 1  # 1 is right -1 is left
        self.health = 4
        self.points = 10
        self.minutes_reward = 1
        
        self.knockback_timer = 0
        self.knockback_direction = 1
        self.pause_timer = 0
        self.kind = "monster"
        self.state = "walk"   # walk / idle / hurt
        self.anim_time = 0

    def take_hit(self, amount, direction):
        self.health -= amount
        if self.health < 0:
            self.health = 0
        self.knockback_timer = KNOCKBACK_FRAMES
        self.knockback_direction = direction

    def is_alive(self):
        return self.health > 0

    def keep_inside_level(self):
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > LEVEL_WIDTH:
            self.rect.right = LEVEL_WIDTH

    def move(self):
        if self.knockback_timer > 0:
            self.rect.x += KNOCKBACK_SPEED * self.knockback_direction
            self.keep_inside_level()
            self.knockback_timer -= 1
            if self.knockback_timer == 0:
                self.pause_timer = MONSTER_PAUSE_FRAMES
            return

        if self.pause_timer > 0:
            self.pause_timer -= 1
            return

        self.rect.x += self.speed * self.direction
        if self.rect.left <= 0 or self.rect.right >= LEVEL_WIDTH:
            self.direction = -self.direction
        self.keep_inside_level()

    def update_animation(self):
        if self.knockback_timer > 0:
            new_state = "hurt"
        elif self.pause_timer > 0:
            new_state = "idle"
        else:
            new_state = "walk"
        if new_state != self.state:
            self.state = new_state
            self.anim_time = 0
        self.anim_time += 1

    def update(self):
        self.move()
        self.update_animation()