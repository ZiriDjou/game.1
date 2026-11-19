import pygame
from views.hud_view import HUDView
from views.game_over_view import GameOverView
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, GROUND_Y, LEVEL_WIDTH
from views.camera import Camera
from models.player import Player

from views.player_view import PlayerView

from controllers.input_controller import InputController
from views.background_view import BackgroundView
from factories.monster_factory import TicklerFactory, BorrowerFactory
from factories.theme_factory import FrozenTownTheme




class GameController:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("THE DAY THAT NEVER ENDED")
        self.clock = pygame.time.Clock()
        self.running = True
        self.camera = Camera()
        self.input_controller = InputController()

        self.theme = FrozenTownTheme()
        self.monster_factory = TicklerFactory()

        self.reset()

        self.hero_view = PlayerView()
        self.monster_view = self.theme.create_monster_view()
        self.hud_view = HUDView()
        self.background_view = self.theme.create_background_view()
        self.game_over_view = GameOverView()


    def reset(self):
        self.hero = Player("Ava")
        self.monster = self.monster_factory.create_monster(1000)
        self.game_over = False


    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN and event.key == pygame.K_j and not self.game_over:
                attack_box = self.hero.attack()
                if self.monster.is_alive() and attack_box.colliderect(self.monster.rect):
                    self.monster.take_hit(1, self.hero.facing)
                    print("Hit! Monster health:", self.monster.health)
                    if not self.monster.is_alive():
                        self.hero.score += self.monster.points
                        print("monster defeated! Score:", self.hero.score)
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r and self.game_over:
                self.reset()
    def update(self):
        if self.game_over:
            return
        self.hero.update(
            self.input_controller.get_move_direction(),
            self.input_controller.is_jump_held(),
        )

        if self.monster.is_alive():
            self.monster.update()
            if self.hero.rect.colliderect(self.monster.rect):
                if self.hero.rect.centerx < self.monster.rect.centerx:
                    push = -1
                else:
                    push = 1
                self.hero.get_hurt(1, push)

        self.camera.update(self.hero.rect)
        if not self.hero.is_alive():
            self.game_over = True

    def draw(self):
        self.background_view.draw(self.screen, self.camera)
        self.hero_view.draw(self.screen, self.camera, self.hero)
        if self.monster.is_alive():
            self.monster_view.draw(self.screen, self.camera, self.monster)

        self.hud_view.draw(self.screen, self.hero)

        if self.game_over:
            self.game_over_view.draw(self.screen)
        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        pygame.quit()