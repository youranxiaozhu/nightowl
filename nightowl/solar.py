"""Calculate sunrise and sunset times from coordinates."""

from datetime import datetime, timedelta

from suntime import Sun


def get_sun_times(lat, lon, offset_minutes=0):
    """Get sunrise and sunset times for a given location.

    Args:
        lat: Latitude in decimal degrees.
        lon: Longitude in decimal degrees.
        offset_minutes: Minutes to shift sunrise/sunset (positive = later).

    Returns:
        Tuple of (sunrise, sunset) as timezone-aware datetime objects.
    """
    sun = Sun(lat, lon)

    today = datetime.now().date()
    sunrise = sun.get_local_sunrise_time(today)
    sunset = sun.get_local_sunset_time(today)

    if offset_minutes != 0:
        offset = timedelta(minutes=offset_minutes)
        sunrise += offset
        sunset += offset

    return sunrise, sunset


def is_dark_now(lat, lon, offset_minutes=0):
    """Check if it's currently dark at the given location.

    Args:
        lat: Latitude in decimal degrees.
        lon: Longitude in decimal degrees.
        offset_minutes: Minutes to shift sunrise/sunset.

    Returns:
        True if current time is outside sunrise-sunset window.
    """
    sunrise, sunset = get_sun_times(lat, lon, offset_minutes)
    now = datetime.now(sunrise.tzinfo)
    return now < sunrise or now >= sunset
