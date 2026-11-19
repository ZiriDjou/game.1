import pygame
from settings import LEVEL_WIDTH, GROUND_Y


class Player:
    def __init__(self, name):
        self.name = name
        self.health = 5
        self.max_health = 5
        self.score = 0
        self.minutes = 0
        self.rect = pygame.Rect(100, 500, 50, 80)
        self.speed = 5
        self.velocity_y = 0
        self.gravity = 1
        self.jump_strength = -18
        self.on_ground = False
        self.ground_y = GROUND_Y
        self.facing = 1
        self.invincible_timer = 0
        self.knockback_timer = 0
        self.knockback_direction = 1
        self.is_moving = False

    # take_damage, get_hurt, attack, heal, is_alive, add_minutes:
    # copy them over EXACTLY as they are in your old file.

    def take_damage(self, amount):
        self.health = self.health - amount
        if self.health < 0:
            self.health = 0
        print(self.name, "was hit! Health is now", self.health)

    def get_hurt(self, amount, direction):
        if not self.is_alive():
            return
        if self.invincible_timer > 0:
            return
        self.take_damage(amount)
        self.invincible_timer = 60
        self.knockback_timer = 10
        self.knockback_direction = direction

    def attack(self):
        if self.facing == 1:
            return pygame.Rect(self.rect.right, self.rect.y, 40, self.rect.height)
        return pygame.Rect(self.rect.left - 40, self.rect.y, 40, self.rect.height)

    def heal(self, amount):
        self.health = self.health + amount
        if self.health > self.max_health:
            self.health = self.max_health
        print(self.name, "healed! health is now", self.health)

    def is_alive(self):
        return self.health > 0

    def add_minutes(self, amount):
        self.minutes = self.minutes + amount
        print(self.name, "has survived for", self.minutes, "minutes")

    def update(self, move_direction, jump_held):
        # move_direction: -1 = left, 0 = none, 1 = right
        self.is_moving = False
        if self.invincible_timer > 0:
            self.invincible_timer -= 1

        if self.knockback_timer > 0:
            self.rect.x += 8 * self.knockback_direction
            self.knockback_timer -= 1

        if self.knockback_timer == 0:
            if move_direction != 0:
                self.rect.x += self.speed * move_direction
                self.facing = move_direction
                self.is_moving = True

            if self.rect.left < 0:
                self.rect.left = 0
            if self.rect.right > LEVEL_WIDTH:
                self.rect.right = LEVEL_WIDTH

            if jump_held and self.on_ground:
                self.velocity_y = self.jump_strength

            self.velocity_y += self.gravity
            self.rect.y += self.velocity_y

            if self.rect.bottom >= self.ground_y:
                self.rect.bottom = self.ground_y
                self.velocity_y = 0
                self.on_ground = True
            else:
                self.on_ground = False