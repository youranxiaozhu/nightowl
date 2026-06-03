"""macOS theme switcher using osascript."""

import subprocess

from nightowl.themes.base import ThemeSwitcher


class MacOSThemeSwitcher(ThemeSwitcher):
    """Toggle dark mode on macOS using osascript."""

    def set_mode(self, dark: bool):
        """Set dark/light mode on macOS.

        Args:
            dark: True for dark mode, False for light mode.
        """
        value = "true" if dark else "false"
        script = (
            f'tell application "System Events" '
            f'to tell appearance preferences '
            f'to set dark mode to {value}'
        )
        subprocess.run(
            ["osascript", "-e", script],
            check=True,
            capture_output=True,
        )

    def is_dark(self) -> bool:
        """Check if macOS is currently in dark mode.

        Returns:
            True if dark mode is active.
        """
        script = (
            'tell application "System Events" '
            'to tell appearance preferences '
            'to get dark mode'
        )
        result = subprocess.run(
            ["osascript", "-e", script],
            capture_output=True,
            text=True,
            check=True,
        )
        return result.stdout.strip().lower() == "true"
