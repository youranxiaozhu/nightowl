"""Abstract base class for theme switchers."""

from abc import ABC, abstractmethod


class ThemeSwitcher(ABC):
    """Abstract base class for OS-specific theme switchers."""

    @abstractmethod
    def set_mode(self, dark: bool):
        """Set the system theme mode.

        Args:
            dark: True for dark mode, False for light mode.
        """
        pass

    @abstractmethod
    def is_dark(self) -> bool:
        """Check if the system is currently in dark mode.

        Returns:
            True if dark mode is active.
        """
        pass

    def toggle(self):
        """Toggle between dark and light mode."""
        self.set_mode(not self.is_dark())
