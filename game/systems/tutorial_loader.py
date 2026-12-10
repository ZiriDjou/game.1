import json
from pathlib import Path


class TutorialLoadError(ValueError):
    """Raised when the tutorial file is missing or does not match its schema."""


class TutorialLoader:
    def __init__(self, tutorial_path=None):
        project_root = Path(__file__).resolve().parents[1]
        self.tutorial_path = (
            project_root / "data" / "tutorial" / "tutorial.json"
            if tutorial_path is None
            else Path(tutorial_path)
        )

    def load(self):
        try:
            data = json.loads(self.tutorial_path.read_text(encoding="utf-8"))
        except FileNotFoundError as error:
            raise TutorialLoadError(
                "Tutorial file not found: " + str(self.tutorial_path)
            ) from error
        except OSError as error:
            raise TutorialLoadError(
                "Could not read tutorial file "
                + str(self.tutorial_path) + ": " + str(error)
            ) from error
        except UnicodeDecodeError as error:
            raise TutorialLoadError(
                "Tutorial file is not valid UTF-8: " + str(error)
            ) from error
        except json.JSONDecodeError as error:
            raise TutorialLoadError(
                "Invalid JSON in " + str(self.tutorial_path)
                + " at line " + str(error.lineno)
                + ", column " + str(error.colno)
                + ": " + error.msg
            ) from error

        if not isinstance(data, dict) or not isinstance(data.get("steps"), list):
            raise TutorialLoadError("'steps' must be a JSON array")
        if not data["steps"]:
            raise TutorialLoadError("'steps' must contain at least one tutorial step")

        for index, step in enumerate(data["steps"]):
            location = "steps[" + str(index) + "]"
            if not isinstance(step, dict):
                raise TutorialLoadError("'" + location + "' must be a JSON object")
            for field in ("title", "instruction"):
                value = step.get(field)
                if not isinstance(value, str) or not value.strip():
                    raise TutorialLoadError(
                        "'" + location + "." + field + "' must be a non-empty string"
                    )

        return data["steps"]
