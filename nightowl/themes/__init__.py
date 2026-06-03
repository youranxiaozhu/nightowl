"""Theme switchers for different operating systems."""

import sys

from nightowl.themes.base import ThemeSwitcher
from nightowl.themes.macos import MacOSThemeSwitcher
from nightowl.themes.windows import WindowsThemeSwitcher
from nightowl.themes.linux import LinuxThemeSwitcher


def get_theme_switcher():
    """Get the appropriate theme switcher for the current OS.

    Returns:
        ThemeSwitcher instance for the current platform.

    Raises:
        RuntimeError: If the current platform is not supported.
    """
    platform = sys.platform

    if platform == "darwin":
        return MacOSThemeSwitcher()
    elif platform == "win32":
        return WindowsThemeSwitcher()
    elif platform.startswith("linux"):
        return LinuxThemeSwitcher()
    else:
        raise RuntimeError(f"Unsupported platform: {platform}")


__all__ = [
    "ThemeSwitcher",
    "MacOSThemeSwitcher",
    "WindowsThemeSwitcher",
    "LinuxThemeSwitcher",
    "get_theme_switcher",
]
