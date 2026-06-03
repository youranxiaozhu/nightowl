"""Linux theme switcher using gsettings or xdg."""

import subprocess
import os

from nightowl.themes.base import ThemeSwitcher


class LinuxThemeSwitcher(ThemeSwitcher):
    """Toggle dark mode on Linux using gsettings (GNOME) or xdg."""

    GNOME_SCHEMA = "org.gnome.desktop.interface"
    GNOME_KEY = "color-scheme"

    def set_mode(self, dark: bool):
        """Set dark/light mode on Linux.

        Args:
            dark: True for dark mode, False for light mode.
        """
        if self._is_gnome():
            self._set_gnome(dark)
        else:
            self._set_xdg(dark)

    def is_dark(self) -> bool:
        """Check if Linux is currently in dark mode.

        Returns:
            True if dark mode is active.
        """
        if self._is_gnome():
            return self._is_dark_gnome()
        return self._is_dark_xdg()

    def _is_gnome(self):
        """Check if running on GNOME desktop."""
        desktop = os.environ.get("XDG_CURRENT_DESKTOP", "").lower()
        session = os.environ.get("DESKTOP_SESSION", "").lower()
        return "gnome" in desktop or "gnome" in session

    def _set_gnome(self, dark: bool):
        """Set dark mode using gsettings for GNOME.

        Args:
            dark: True for dark mode, False for light mode.
        """
        value = "prefer-dark" if dark else "prefer-light"
        subprocess.run(
            [
                "gsettings", "set",
                self.GNOME_SCHEMA,
                self.GNOME_KEY,
                value,
            ],
            check=True,
            capture_output=True,
        )

    def _is_dark_gnome(self) -> bool:
        """Check dark mode status via gsettings.

        Returns:
            True if dark mode is active.
        """
        try:
            result = subprocess.run(
                ["gsettings", "get", self.GNOME_SCHEMA, self.GNOME_KEY],
                capture_output=True,
                text=True,
                check=True,
            )
            return "dark" in result.stdout.lower()
        except subprocess.CalledProcessError:
            return False

    def _set_xdg(self, dark: bool):
        """Set dark mode using xdg settings.

        Args:
            dark: True for dark mode, False for light mode.
        """
        theme = "dark" if dark else "light"
        subprocess.run(
            ["xdg-settings", "set", "color-scheme", theme],
            capture_output=True,
        )

    def _is_dark_xdg(self) -> bool:
        """Check dark mode status via xdg settings.

        Returns:
            True if dark mode is active.
        """
        try:
            result = subprocess.run(
                ["xdg-settings", "get", "color-scheme"],
                capture_output=True,
                text=True,
            )
            return "dark" in result.stdout.lower()
        except (subprocess.CalledProcessError, FileNotFoundError):
            return False
