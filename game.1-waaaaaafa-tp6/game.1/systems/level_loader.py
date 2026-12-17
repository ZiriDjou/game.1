import json
from pathlib import Path
from typing import List, Tuple

import factories.monster_factory as monster_factory
from factories.monster_factory import MonsterFactory
from models.monster import Monster
from models.obstacle import Obstacle
from models.player import Player
from settings import GROUND_Y, LEVEL_WIDTH


class LevelLoadError(ValueError):
    """Raised when a level file is missing or does not match the level schema."""


class LevelLoader:
    def __init__(self, level_path=None):
        project_root = Path(__file__).resolve().parents[1]
        self.level_directory = project_root / "data" / "levels"
        if level_path is None:
            self.level_path = None
        else:
            supplied_path = Path(level_path)
            self.level_path = (
                supplied_path if supplied_path.is_absolute() else project_root / supplied_path
            )
        self.level_id = None
        self.required_minutes = 0
        self.exit_config = None
        self.next_level_id = None

    def load(self, level_id=None) -> Tuple[Player, List[Monster], List[Obstacle]]:
        if level_id is not None:
            level_path = self._path_for_level_id(level_id)
        elif self.level_path is None:
            level_path = self._selected_level_path()
        else:
            level_path = self.level_path
        level_data = self._read_json(level_path, "level file")

        self._validate_level(level_data)

        player_data = level_data["player"]
        player = Player(player_data["name"])
        player.rect.topleft = (player_data["x"], player_data["y"])

        monsters = []
        for index, monster_data in enumerate(level_data["monsters"]):
            factory_name = monster_data["factory"]
            factory_class = getattr(monster_factory, factory_name, None)
            if (
                not isinstance(factory_class, type)
                or factory_class is MonsterFactory
                or not issubclass(factory_class, MonsterFactory)
            ):
                raise LevelLoadError(
                    "Unknown or invalid monster factory '"
                    + factory_name + "' at monsters[" + str(index) + "]"
                )

            monster = factory_class().create_monster(monster_data["x"])
            if not isinstance(monster, Monster):
                raise LevelLoadError(
                    "Factory '" + factory_name + "' did not create a Monster"
                )
            monsters.append(monster)

        required_minutes = level_data["required_minutes"]
        available_minutes = sum(monster.minutes_reward for monster in monsters)
        if required_minutes > available_minutes:
            raise LevelLoadError(
                "Level '" + level_data["id"] + "' requires "
                + str(required_minutes) + " Lost Minutes, but its monsters drop only "
                + str(available_minutes)
            )

        obstacles = [
            Obstacle(item["x"], item["width"], item["height"])
            for item in level_data["obstacles"]
        ]

        self.level_id = level_data["id"]
        self.required_minutes = required_minutes
        self.exit_config = level_data.get("exit")
        self.next_level_id = level_data.get("next_level")
        return player, monsters, obstacles

    def _selected_level_path(self):
        selection_path = self.level_directory / "level_selection.json"
        selection = self._read_json(selection_path, "level selection file")
        if not isinstance(selection, dict) or "active_level" not in selection:
            raise LevelLoadError(
                "'active_level' is required in " + str(selection_path)
            )

        return self._path_for_level_id(selection["active_level"])

    def _path_for_level_id(self, level_id):
        allowed_characters = (
            "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-"
        )
        if (
            not isinstance(level_id, str)
            or not level_id
            or any(character not in allowed_characters for character in level_id)
        ):
            raise LevelLoadError(
                "Level names must contain only letters, numbers, underscores or hyphens"
            )
        return self.level_directory / (level_id + ".json")

    @staticmethod
    def _read_json(path, description):
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except FileNotFoundError as error:
            raise LevelLoadError(description.capitalize() + " not found: " + str(path)) from error
        except OSError as error:
            raise LevelLoadError(
                "Could not read " + description + " " + str(path) + ": " + str(error)
            ) from error
        except UnicodeDecodeError as error:
            raise LevelLoadError(description.capitalize() + " is not valid UTF-8: " + str(path)) from error
        except json.JSONDecodeError as error:
            raise LevelLoadError(
                "Invalid JSON in " + str(path)
                + " at line " + str(error.lineno)
                + ", column " + str(error.colno)
                + ": " + error.msg
            ) from error

    def _validate_level(self, data):
        if not isinstance(data, dict):
            raise LevelLoadError("The level file's top-level value must be a JSON object")

        self._require_fields(
            data, ("id", "required_minutes", "player", "monsters", "obstacles"), "level"
        )
        if not isinstance(data["id"], str) or not data["id"].strip():
            raise LevelLoadError("'id' must be a non-empty string")
        self._require_integer(data["required_minutes"], "required_minutes", minimum=1)

        player_data = data["player"]
        if not isinstance(player_data, dict):
            raise LevelLoadError("'player' must be a JSON object")
        self._require_fields(player_data, ("name", "x", "y"), "player")
        if not isinstance(player_data["name"], str) or not player_data["name"].strip():
            raise LevelLoadError("'player.name' must be a non-empty string")
        self._require_integer(player_data["x"], "player.x", minimum=0)
        self._require_integer(player_data["y"], "player.y", minimum=0)
        if player_data["x"] + 50 > LEVEL_WIDTH:
            raise LevelLoadError("'player.x' places the player outside the level")

        if not isinstance(data["monsters"], list):
            raise LevelLoadError("'monsters' must be a JSON array")
        for index, item in enumerate(data["monsters"]):
            location = "monsters[" + str(index) + "]"
            if not isinstance(item, dict):
                raise LevelLoadError("'" + location + "' must be a JSON object")
            self._require_fields(item, ("factory", "x"), location)
            if not isinstance(item["factory"], str) or not item["factory"].strip():
                raise LevelLoadError("'" + location + ".factory' must be a non-empty string")
            x = self._require_integer(item["x"], location + ".x", minimum=0)
            if x + 50 > LEVEL_WIDTH:
                raise LevelLoadError("'" + location + ".x' places the monster outside the level")

        if not isinstance(data["obstacles"], list):
            raise LevelLoadError("'obstacles' must be a JSON array")
        for index, item in enumerate(data["obstacles"]):
            location = "obstacles[" + str(index) + "]"
            if not isinstance(item, dict):
                raise LevelLoadError("'" + location + "' must be a JSON object")
            self._require_fields(item, ("x", "width", "height"), location)
            x = self._require_integer(item["x"], location + ".x", minimum=0)
            width = self._require_integer(item["width"], location + ".width", minimum=1)
            height = self._require_integer(item["height"], location + ".height", minimum=1)
            if x + width > LEVEL_WIDTH or height > GROUND_Y:
                raise LevelLoadError("'" + location + "' is outside the level bounds")

        if "exit" in data:
            exit_data = data["exit"]
            if not isinstance(exit_data, dict):
                raise LevelLoadError("'exit' must be a JSON object")
            self._require_fields(exit_data, ("x", "width", "height"), "exit")
            x = self._require_integer(exit_data["x"], "exit.x", minimum=0)
            width = self._require_integer(exit_data["width"], "exit.width", minimum=1)
            height = self._require_integer(exit_data["height"], "exit.height", minimum=1)
            if x + width > LEVEL_WIDTH or height > GROUND_Y:
                raise LevelLoadError("'exit' is outside the level bounds")

        if "next_level" in data and data["next_level"] is not None:
            if "exit" not in data:
                raise LevelLoadError("'exit' is required when 'next_level' is set")
            self._path_for_level_id(data["next_level"])

    @staticmethod
    def _require_fields(data, fields, location):
        missing = [field for field in fields if field not in data]
        if missing:
            raise LevelLoadError(
                "Missing required field(s) in " + location + ": " + ", ".join(missing)
            )

    @staticmethod
    def _require_integer(value, field, minimum):
        if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
            raise LevelLoadError(
                "'" + field + "' must be an integer greater than or equal to "
                + str(minimum)
            )
        return value
