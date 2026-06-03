"""Background scheduler that checks and switches dark/light mode."""

import threading
import logging
from datetime import datetime

import schedule as sched_lib
import time

from nightowl.solar import get_sun_times
from nightowl.themes import get_theme_switcher

logger = logging.getLogger(__name__)


class Scheduler:
    """Background scheduler for automatic dark/light mode switching."""

    def __init__(self, config):
        """Initialize the scheduler.

        Args:
            config: Configuration dict with latitude, longitude, offset_minutes, etc.
        """
        self.config = config
        self._running = False
        self._thread = None
        self._switcher = get_theme_switcher()
        self._current_mode = None

    def start(self):
        """Start the scheduler in a background thread."""
        if self._running:
            return

        self._running = True
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

        # Do an immediate check
        self._check_and_switch()

    def stop(self):
        """Stop the scheduler."""
        self._running = False
        sched_lib.clear()
        if self._thread:
            self._thread.join(timeout=5)

    def _run(self):
        """Main scheduler loop."""
        # Check every minute
        sched_lib.every(1).minutes.do(self._check_and_switch)

        while self._running:
            sched_lib.run_pending()
            time.sleep(1)

    def _check_and_switch(self):
        """Check current time against sunrise/sunset and switch mode if needed."""
        try:
            config = self.config
            lat = config["latitude"]
            lon = config["longitude"]
            offset = config.get("offset_minutes", 0)

            # Check for custom schedule override
            if config.get("custom_schedule"):
                return self._check_custom_schedule(config["custom_schedule"])

            # Use sunrise/sunset
            sunrise, sunset = get_sun_times(lat, lon, offset)
            now = datetime.now(sunrise.tzinfo)

            should_be_dark = now < sunrise or now >= sunset

            if self._current_mode is None or self._current_mode != should_be_dark:
                mode = "dark" if should_be_dark else "light"
                logger.info(f"Switching to {mode} mode")
                self._switcher.set_mode(should_be_dark)
                self._current_mode = should_be_dark

        except Exception as e:
            logger.error(f"Error in scheduler: {e}")

    def _check_custom_schedule(self, schedule):
        """Check custom time-based schedule.

        Args:
            schedule: Dict with 'dark_start' and 'dark_end' in HH:MM format.
        """
        now = datetime.now()
        current_time = now.strftime("%H:%M")

        dark_start = schedule["dark_start"]
        dark_end = schedule["dark_end"]

        # Handle schedule that wraps around midnight
        if dark_start <= dark_end:
            # e.g., 22:00 - 06:00
            should_be_dark = current_time >= dark_start or current_time < dark_end
        else:
            # e.g., 07:00 - 19:00 (normal: dark outside these hours)
            should_be_dark = current_time >= dark_start or current_time < dark_end

        if self._current_mode is None or self._current_mode != should_be_dark:
            mode = "dark" if should_be_dark else "light"
            logger.info(f"Switching to {mode} mode (custom schedule)")
            self._switcher.set_mode(should_be_dark)
            self._current_mode = should_be_dark
