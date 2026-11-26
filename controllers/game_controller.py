import pygame
from views.hud_view import HUDView
from views.game_over_view import GameOverView
from views.projectile_view import ProjectileView

from views.camera import Camera
from models.player import Player

from views.player_view import PlayerView

from controllers.input_controller import InputController

from views.obstacle_view import ObstacleView
from models.obstacle import Obstacle
from factories.theme_factory import FrozenTownTheme

from settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS
from factories.monster_factory import TicklerFactory, BorrowerFactory
from systems.character_group import CharacterGroup
from systems.combat_system import CombatSystem
from views.reward_view import RewardView



class GameController:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("THE DAY THAT NEVER ENDED")
        self.clock = pygame.time.Clock()
        self.running = True
        self.camera = Camera()
        self.input_controller = InputController()
        self.combat = CombatSystem()

        self.theme = FrozenTownTheme()
        

        self.reset()

        self.hero_view = PlayerView()
        self.monster_view = self.theme.create_monster_view()
        self.projectile_view = ProjectileView()

        self.reward_view=RewardView()
        self.obstacle_view = ObstacleView()
        self.hud_view = HUDView()
        self.background_view = self.theme.create_background_view()
        self.game_over_view = GameOverView()


    def reset(self):
        self.hero = Player("Ava")
        self.monsters = CharacterGroup()
        self.projectile= CharacterGroup()
        self.rewards=CharacterGroup()
        self.obstacles = CharacterGroup()
        for x, width, height in [(500, 70, 60), (1300, 90, 100), (2200, 70, 60), (3000, 120, 90)]:
            self.obstacles.add(Obstacle(x, width, height))
        spawns = [(TicklerFactory(), 1000), (BorrowerFactory(), 1800), (TicklerFactory(), 2600)]
        for factory, x in spawns:
            self.monsters.add(factory.create_monster(x))
        self.game_over = False


    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN and event.key == pygame.K_j and not self.game_over:
                bullet = self.hero.shoot()
                if bullet:
                    self.projectile.add(bullet)
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r and self.game_over:
                self.reset()

    def update(self):
        if self.game_over:
            return
        solids = [obstacle.rect for obstacle in self.obstacles.members]

        self.hero.update(
            self.input_controller.get_move_direction(),
            self.input_controller.is_jump_held(),
            solids,
        )

        self.monsters.remove_dead()
        self.monsters.update(solids)
        self.combat.monsters_touch_player(self.hero, self.monsters)
        self.projectile.remove_dead()
        self.projectile.update()
        self.combat.bullets_hit_obstacles(self.projectile, solids)
        self.combat.bullets_hit_monsters(self.projectile, self.monsters, self.rewards)

        self.rewards.remove_dead()
        self.rewards.update()
        self.combat.hero_collects_rewards(self.hero, self.rewards)

        self.camera.update(self.hero.rect)
        if not self.hero.is_alive():
            self.game_over = True

    def draw(self):
        self.background_view.draw(self.screen, self.camera)
        self.obstacles.draw(self.screen, self.camera, self.obstacle_view)
        self.rewards.draw(self.screen, self.camera, self.reward_view)
        self.hero_view.draw(self.screen, self.camera, self.hero)

        self.monsters.draw(self.screen, self.camera, self.monster_view)
        self.projectile.draw(self.screen,self.camera,self.projectile_view)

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