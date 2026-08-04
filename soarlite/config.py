"""Locate and load soarlite configuration and state paths."""
import os
from pathlib import Path

import yaml


def _xdg(var, fallback):
    value = os.environ.get(var)
    if value:
        return Path(value)
    return Path(os.path.expanduser("~")) / fallback


def config_path():
    return _xdg("XDG_CONFIG_HOME", ".config") / "soarlite" / "integrations.yaml"


def state_path():
    return _xdg("XDG_DATA_HOME", ".local/share") / "soarlite" / "state.db"


def load_config(path=None):
    path = Path(path) if path else config_path()
    if not path.exists():
        raise SystemExit(f"soarlite: no integrations config at {path}")
    with open(path) as fh:
        return yaml.safe_load(fh) or {}
