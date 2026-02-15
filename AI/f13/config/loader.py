# file: f13/config/loader.py

from pathlib import Path
from typing import Any, Dict

import yaml


CONFIG_DIR = Path(__file__).resolve().parent
ROOT_DIR = CONFIG_DIR.parent


def load_yaml(path: Path) -> dict:
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def load_config() -> dict:
    """
    Load configuration from defaults.yaml and config.yaml,
    with config.yaml overriding defaults.
    """
    defaults = load_yaml(CONFIG_DIR / "defaults.yaml")
    user = load_yaml(CONFIG_DIR / "config.yaml")

    merged = defaults.copy()
    merged.update(user)
    return merged