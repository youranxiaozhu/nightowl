"""Windows theme switcher using registry."""

import subprocess

from nightowl.themes.base import ThemeSwitcher


class WindowsThemeSwitcher(ThemeSwitcher):
    """Toggle dark mode on Windows via registry."""

    REG_PATH = r"HKCU\Software\Microsoft\Windows\CurrentVersion\Themes\Personalize"
    REG_KEY = "AppsUseLightTheme"

    def set_mode(self, dark: bool):
        """Set dark/light mode on Windows.

        Args:
            dark: True for dark mode, False for light mode.
        """
        # 0 = dark mode, 1 = light mode
        value = "0" if dark else "1"
        subprocess.run(
            [
                "reg", "add", self.REG_PATH,
                "/v", self.REG_KEY,
                "/t", "REG_DWORD",
                "/d", value,
                "/f",
            ],
            check=True,
            capture_output=True,
        )

    def is_dark(self) -> bool:
        """Check if Windows is currently in dark mode.

        Returns:
            True if dark mode is active.
        """
        try:
            result = subprocess.run(
                ["reg", "query", self.REG_PATH, "/v", self.REG_KEY],
                capture_output=True,
                text=True,
                check=True,
            )
            # Parse output to find the value
            for line in result.stdout.splitlines():
                if self.REG_KEY in line:
                    # Value is 0x0 for dark, 0x1 for light
                    return "0x0" in line
            return False
        except subprocess.CalledProcessError:
            return False
