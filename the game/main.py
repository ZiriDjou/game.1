
from controllers.game_controller import GameController
from aop_monitor import run_monitored_game


def main():
    # Create the game
    game = GameController()

    # Run the game with AOP monitoring
    run_monitored_game(game)


if __name__ == "__main__":
    main()
