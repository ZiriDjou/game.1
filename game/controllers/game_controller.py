import pygame
from views.hud_view import HUDView
from views.game_over_view import GameOverView
from views.projectile_view import ProjectileView
from views.camera import Camera
from views.player_view import PlayerView
from controllers.input_controller import InputController
from views.obstacle_view import ObstacleView
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS
from models.exit_door import ExitDoor
from systems.character_group import CharacterGroup
from systems.combat_system import CombatSystem
from systems.level_loader import LevelLoader
from views.reward_view import RewardView
from views.menu_view import MenuView
from views.exit_door_view import ExitDoorView
from views.level_transition_view import LevelTransitionView
from systems.tutorial_loader import TutorialLoader
from views.tutorial_view import TutorialView
from patterns.shooting_observer import (
    ShootingEventSubject,
    SoundSystemObserver,
    AmmoSystemObserver,
    InfoPanelObserver,
)
from patterns.theme_facade import ThemeFacade


TRANSITION_DURATION = 180
TRANSITION_LOAD_FRAME = TRANSITION_DURATION // 2


class GameController:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("THE DAY THAT NEVER ENDED")
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = "menu"
        self.camera = Camera()
        self.input_controller = InputController()
        self.combat = CombatSystem()
        self.level_loader = LevelLoader()
        self.tutorial_steps = TutorialLoader().load()
        self.tutorial_step_index = 0
        self.current_level_id = None
        self.transition_target = None
        self.transition_frame = 0
        self.transition_level_loaded = False
        self.interact_requested = False

        # Observer Pattern: shooting event subject + concrete observers
        self.shooting_events = ShootingEventSubject()
        self.sound_observer = SoundSystemObserver()
        self.ammo_observer = AmmoSystemObserver(max_ammo=30, reload_frames=90)
        self.info_observer = InfoPanelObserver()
        self.shooting_events.attach(self.sound_observer)
        self.shooting_events.attach(self.ammo_observer)
        self.shooting_events.attach(self.info_observer)

        self.hero_view = PlayerView()
        self.obstacle_view = ObstacleView()
        self.hud_view = HUDView()
        self.tutorial_view = TutorialView()
        self.game_over_view = GameOverView()
        self.exit_door_view = ExitDoorView()
        self.level_transition_view = LevelTransitionView()

        # Facade Pattern: unified Theme switcher (sets background, monsters, bullets, rewards, player tint, sound)
        self.theme_facade = ThemeFacade(self)
        self.menu_view = None
        self.theme_facade.apply_theme("frozen_town")
        self.menu_view = MenuView(self.background_view, self.camera)

        self.reset()

    def reset(self, level_id=None, preserve_health=False):
        previous_health = self.hero.health if preserve_health else None
        requested_level = level_id or self.current_level_id
        self.hero, monsters, obstacles = self.level_loader.load(requested_level)
        if previous_health is not None:
            self.hero.health = min(previous_health, self.hero.max_health)
        self.current_level_id = self.level_loader.level_id
        self.required_minutes = self.level_loader.required_minutes
        self.next_level_id = self.level_loader.next_level_id

        self.monsters = CharacterGroup()
        for monster in monsters:
            self.monsters.add(monster)

        self.projectile = CharacterGroup()
        self.rewards = CharacterGroup()
        self.obstacles = CharacterGroup()
        for obstacle in obstacles:
            self.obstacles.add(obstacle)
        self.exit_door = None
        if self.level_loader.exit_config is not None:
            exit_data = self.level_loader.exit_config
            self.exit_door = ExitDoor(
                exit_data["x"], exit_data["width"], exit_data["height"]
            )
        self.interact_requested = False
        self.camera.update(self.hero.rect)
        self.game_over = False
        self.ammo_observer.reset()
        self.info_observer.reset()

    def _begin_tutorial(self):
        self.reset()
        self.tutorial_step_index = 0
        self.state = "tutorial"

    def _try_shoot(self):
        cost = self.hero.shooting_strategy.ammo_cost
        if not self.ammo_observer.can_shoot(cost):
            return
        bullets = self.hero.shoot()
        if bullets:
            for bullet in bullets:
                self.projectile.add(bullet)
            self.shooting_events.notify({
                "strategy": self.hero.shooting_strategy.name,
                "ammo_cost": cost,
                "bullet_count": len(bullets),
                "player": self.hero,
            })

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.running = False

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.state == "menu":
                    action = self.menu_view.action_at(event.pos)
                    if action == "play":
                        self.state = "story"
                    elif action == "exit":
                        self.running = False
                elif self.state == "story":
                    action = self.menu_view.story_action_at(event.pos)
                    if action == "continue":
                        self._begin_tutorial()

            if (
                event.type == pygame.KEYDOWN
                and event.key == pygame.K_RETURN
                and self.state == "menu"
            ):
                self.state = "story"

            elif (
                event.type == pygame.KEYDOWN
                and event.key == pygame.K_RETURN
                and self.state == "story"
            ):
                self._begin_tutorial()

            elif (
                event.type == pygame.KEYDOWN
                and event.key == pygame.K_RETURN
                and self.state == "tutorial"
            ):
                self.tutorial_step_index += 1
                if self.tutorial_step_index >= len(self.tutorial_steps):
                    self.state = "playing"

            if event.type == pygame.KEYDOWN and event.key == pygame.K_t:
                self.theme_facade.next_theme()

            if (
                event.type == pygame.KEYDOWN
                and self.state in ("playing", "tutorial")
                and not self.game_over
            ):
                if event.key == pygame.K_j:
                    self._try_shoot()
                elif event.key == pygame.K_q:
                    self.hero.cycle_shooting_strategy()
                elif event.key == pygame.K_1:
                    self.hero.set_shooting_strategy_by_index(0)
                elif event.key == pygame.K_2:
                    self.hero.set_shooting_strategy_by_index(1)
                elif event.key == pygame.K_3:
                    self.hero.set_shooting_strategy_by_index(2)
                elif event.key == pygame.K_4:
                    self.hero.set_shooting_strategy_by_index(3)
                elif event.key == pygame.K_k:
                    self.ammo_observer.start_reload()

            if (
                event.type == pygame.KEYDOWN
                and event.key == pygame.K_r
                and self.state == "game_over"
            ):
                self.reset()
                self.state = "playing"

            if (
                event.type == pygame.KEYDOWN
                and event.key == pygame.K_e
                and self.state == "playing"
                and not self.game_over
            ):
                self.interact_requested = True

    def update(self):
        if self.state == "transition":
            self.transition_frame += 1
            if (
                self.transition_frame >= TRANSITION_LOAD_FRAME
                and not self.transition_level_loaded
            ):
                self.reset(self.transition_target, preserve_health=True)
                self.transition_level_loaded = True
            if self.transition_frame >= TRANSITION_DURATION:
                self.state = "playing"
                self.transition_target = None
            return

        if self.state not in ("playing", "tutorial") or self.game_over:
            return
        solids = [obstacle.rect for obstacle in self.obstacles.members]

        self.hero.update(
            self.input_controller.get_move_direction(),
            self.input_controller.is_jump_held(),
            solids,
        )
        self.ammo_observer.update()
        self.info_observer.update()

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

        if self.exit_door is not None:
            self.exit_door.update_lock(self.hero.minutes, self.required_minutes)

        self.camera.update(self.hero.rect)
        if not self.hero.is_alive():
            self.game_over = True
            self.state = "game_over"
            self.interact_requested = False
            return

        if self.interact_requested:
            self.interact_requested = False
            if (
                self.exit_door is not None
                and self.exit_door.unlocked
                and self.exit_door.is_near(self.hero.rect)
                and self.next_level_id is not None
            ):
                self.transition_target = self.next_level_id
                self.transition_frame = 0
                self.transition_level_loaded = False
                self.state = "transition"

    def draw(self):
        if self.state == "menu":
            self.menu_view.draw_menu(self.screen)
            pygame.display.flip()
            return

        if self.state == "story":
            self.menu_view.draw_story(self.screen)
            pygame.display.flip()
            return

        if self.state == "transition":
            self.background_view.draw(self.screen, self.camera)
            self.level_transition_view.draw(
                self.screen,
                self.transition_frame,
                TRANSITION_DURATION,
                self.transition_target,
            )
            pygame.display.flip()
            return

        self.background_view.draw(self.screen, self.camera)
        self.obstacles.draw(self.screen, self.camera, self.obstacle_view)
        if self.exit_door is not None:
            self.exit_door_view.draw(
                self.screen,
                self.camera,
                self.exit_door,
                self.hero.rect,
                self.hero.minutes,
                self.required_minutes,
            )
        self.rewards.draw(self.screen, self.camera, self.reward_view)
        self.hero_view.draw(self.screen, self.camera, self.hero)

        self.monsters.draw(self.screen, self.camera, self.monster_view)
        self.projectile.draw(self.screen, self.camera, self.projectile_view)

        self.hud_view.draw(
            self.screen,
            self.hero,
            self.required_minutes,
            ammo_observer=self.ammo_observer,
            info_observer=self.info_observer,
            theme_name=self.theme_facade.current_theme_name,
        )

        if self.state == "tutorial":
            self.tutorial_view.draw(
                self.screen,
                self.tutorial_steps[self.tutorial_step_index],
                self.tutorial_step_index,
                len(self.tutorial_steps),
            )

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