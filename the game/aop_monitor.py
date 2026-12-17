
import aspectlib
import time
from contextlib import ExitStack

from controllers.game_controller import GameController
from systems.level_loader import LevelLoader
from models.player import Player
from models.monster import Monster
from models.reward import Reward


# Statistics
GAME_STATS = {
    "monsters_defeated": 0
}


# General logging and profiling aspect
def create_monitor(label, profiling=False):

    @aspectlib.Aspect
    def monitor(*args, **kwargs):

        print(f"[LOG] {label} - Started")

        start = time.perf_counter()

        result = yield aspectlib.Proceed

        print(f"[LOG] {label} - Completed")

        if profiling:
            elapsed = time.perf_counter() - start
            print(
                f"[PROFILING] {label}: "
                f"{elapsed:.6f} seconds"
            )

        yield aspectlib.Return(result)

    return monitor


# Monitor monster defeat event
def create_defeat_monitor():

    @aspectlib.Aspect
    def monitor(*args, **kwargs):

        result = yield aspectlib.Proceed

        GAME_STATS["monsters_defeated"] += 1

        print("[EVENT] Monster defeated!")
        print(
            "[STATS] Monsters defeated:",
            GAME_STATS["monsters_defeated"]
        )

        yield aspectlib.Return(result)

    return monitor


# Run the game with AOP monitoring
def run_monitored_game(game):

    with ExitStack() as stack:

        # 1. Log game events

        stack.enter_context(aspectlib.weave(
            GameController.run,
            create_monitor("Game started"),
            lazy=True
        ))

        stack.enter_context(aspectlib.weave(
            Monster.take_hit,
            create_monitor("Monster hit"),
            lazy=True
        ))

        stack.enter_context(aspectlib.weave(
            Reward.collect,
            create_monitor("Reward collected"),
            lazy=True
        ))

        # 2. Log and measure shooting

        stack.enter_context(aspectlib.weave(
            GameController._try_shoot,
            create_monitor("Player shooting", profiling=True),
            lazy=True
        ))

        # 3. Measure performance

        stack.enter_context(aspectlib.weave(
            LevelLoader.load,
            create_monitor("Level loading", profiling=True),
            lazy=True
        ))

        stack.enter_context(aspectlib.weave(
            Player.update,
            create_monitor("Player update", profiling=True),
            lazy=True
        ))

        # 4. Monitor monster defeat

        stack.enter_context(aspectlib.weave(
            Monster.drop_reward,
            create_defeat_monitor(),
            lazy=True
        ))

        # Start the game
        game.run()
