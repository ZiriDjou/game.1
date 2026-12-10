import pygame
from models.collision import move_x
from patterns.shooting_strategy import (
    ALL_SHOOTING_STRATEGIES,
    SingleShotStrategy,
)
from settings import (
    LEVEL_WIDTH, GROUND_Y, PLAYER_MAX_HEALTH, PLAYER_SPEED, PLAYER_JUMP_STRENGTH,
    GRAVITY, INVINCIBLE_FRAMES, KNOCKBACK_SPEED, KNOCKBACK_FRAMES,
)


class Player:
    def __init__(self, name):
        self.name = name
        self.health = PLAYER_MAX_HEALTH
        self.max_health = PLAYER_MAX_HEALTH

        self.minutes = 0
        self.rect = pygame.Rect(100, 500, 50, 80)
        self.speed = PLAYER_SPEED
        self.velocity_y = 0
        self.gravity = GRAVITY
        self.jump_strength = PLAYER_JUMP_STRENGTH
        self.on_ground = False
        self.ground_y = GROUND_Y
        self.facing = 1
        self.invincible_timer = 0
        self.shoot_timer = 0
        self.knockback_timer = 0
        self.knockback_direction = 1
        self.is_moving = False
        self.state = "idle"   # idle or run or jump the possible states
        self.anim_time = 0    # frames spent in the current state

        # Strategy Pattern: active shooting behavior
        self._strategy_index = 0
        self.shooting_strategy = SingleShotStrategy()

    def set_shooting_strategy(self, strategy):
        self.shooting_strategy = strategy
        for idx, cls in enumerate(ALL_SHOOTING_STRATEGIES):
            if isinstance(strategy, cls):
                self._strategy_index = idx
                break

    def set_shooting_strategy_by_index(self, index):
        if 0 <= index < len(ALL_SHOOTING_STRATEGIES):
            self._strategy_index = index
            self.shooting_strategy = ALL_SHOOTING_STRATEGIES[index]()

    def cycle_shooting_strategy(self):
        next_idx = (self._strategy_index + 1) % len(ALL_SHOOTING_STRATEGIES)
        self.set_shooting_strategy_by_index(next_idx)
        return self.shooting_strategy.name

    def take_damage(self, amount):
        self.health = self.health - amount
        if self.health < 0:
            self.health = 0

    def get_hurt(self, amount, direction):
        if not self.is_alive():
            return
        if self.invincible_timer > 0:
            return
        self.take_damage(amount)
        self.invincible_timer = INVINCIBLE_FRAMES
        self.knockback_timer = KNOCKBACK_FRAMES
        self.knockback_direction = direction

    def shoot(self):
        if self.shoot_timer > 0 or not self.is_alive():
            return []
        self.shoot_timer = self.shooting_strategy.cooldown
        return self.shooting_strategy.shoot(self)

    def heal(self, amount):
        self.health = self.health + amount
        if self.health > self.max_health:
            self.health = self.max_health

    def is_alive(self):
        return self.health > 0

    def add_minutes(self, amount):
        self.minutes = self.minutes + amount

    def keep_inside_level(self):
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > LEVEL_WIDTH:
            self.rect.right = LEVEL_WIDTH

    def apply_gravity(self, solids):
        self.velocity_y += self.gravity
        self.rect.y += self.velocity_y
        self.on_ground = False

        for solid in solids:
            if self.rect.colliderect(solid):
                if self.velocity_y > 0:      # falling land on top
                    self.rect.bottom = solid.top
                    self.on_ground = True
                elif self.velocity_y < 0:    # rising bump the head
                    self.rect.top = solid.bottom
                self.velocity_y = 0

        if self.rect.bottom >= self.ground_y:
            self.rect.bottom = self.ground_y
            self.velocity_y = 0
            self.on_ground = True

    def update(self, move_direction, jump_held, solids):
        # move_direction: -1 = left, 0 = none, 1 = right
        self.is_moving = False
        if self.invincible_timer > 0:
            self.invincible_timer -= 1
        if self.shoot_timer > 0:
            self.shoot_timer -= 1

        if self.knockback_timer > 0:
            move_x(self.rect, KNOCKBACK_SPEED * self.knockback_direction, solids)
            self.knockback_timer -= 1
        else:
            if move_direction != 0:
                move_x(self.rect, self.speed * move_direction, solids)
                self.facing = move_direction
                self.is_moving = True
            if jump_held and self.on_ground:
                self.velocity_y = self.jump_strength

        self.keep_inside_level()
        self.apply_gravity(solids)
        self.update_animation()

    def update_animation(self):
        if not self.on_ground:
            new_state = "jump"
        elif self.is_moving:
            new_state = "run"
        else:
            new_state = "idle"
        if new_state != self.state:
            self.state = new_state
            self.anim_time = 0
        self.anim_time += 1