"""Configuration management for NightOwl."""

import os
from pathlib import Path

import yaml


DEFAULT_CONFIG = {
    "latitude": None,
    "longitude": None,
    "offset_minutes": 0,
    "custom_schedule": None,
}

CONFIG_DIR = Path.home() / ".nightowl"
CONFIG_FILE = CONFIG_DIR / "config.yaml"


def get_config_path():
    """Get the path to the configuration file."""
    return CONFIG_FILE


def load_config():
    """Load configuration from YAML file.

    Returns:
        Configuration dict. Creates default config if file doesn't exist.
    """
    if not CONFIG_FILE.exists():
        return DEFAULT_CONFIG.copy()

    try:
        with open(CONFIG_FILE, "r") as f:
            config = yaml.safe_load(f)
            if config is None:
                return DEFAULT_CONFIG.copy()
            return config
    except (yaml.YAMLError, OSError):
        return DEFAULT_CONFIG.copy()


def save_config(config):
    """Save configuration to YAML file.

    Args:
        config: Configuration dict to save.
    """
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)

    with open(CONFIG_FILE, "w") as f:
        yaml.dump(config, f, default_flow_style=False)


def reset_config():
    """Reset configuration to defaults."""
    save_config(DEFAULT_CONFIG.copy())
