from __future__ import annotations
import pathlib
from typing import Any, Dict

import yaml  # pip install pyyaml

# Path to the /configs directory from this file
_CONFIG_DIR = pathlib.Path(__file__).parents[2] / "configs"

def load_yaml(file_name: str) -> Dict[str, Any]:
    """
    Load a YAML file from the project's ./configs directory.
    Supports .yml and .yaml files.

    Example:
        data = load_yaml("users.yml")
        username = data["login_users"]["standard"]["username"]
    """
    path = _CONFIG_DIR / file_name

    if path.suffix.lower() not in (".yml", ".yaml"):
        raise ValueError(
            f"Unsupported file extension '{path.suffix}'. "
            "Use a .yml or .yaml file."
        )
    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {path}")

    try:
        with path.open("r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
            return data or {}
    except yaml.YAMLError as e:
        # Surface YAML syntax errors clearly (line/column when available)
        raise ValueError(f"Invalid YAML in {path}: {e}") from e