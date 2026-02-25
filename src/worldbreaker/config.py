import tomllib
from pathlib import Path

_CONFIG_PATH = Path(__file__).parent.parent.parent / "config.toml"


def load_config(path: Path = _CONFIG_PATH) -> dict:
    with open(path, "rb") as f:
        return tomllib.load(f)


# Module-level singleton — import `config` anywhere in the project
config = load_config()
