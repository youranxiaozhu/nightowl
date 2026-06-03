"""CLI entry point for NightOwl."""

import sys
import time
import signal

import click

from nightowl.config import load_config, save_config
from nightowl.location import detect_location, validate_coordinates
from nightowl.solar import get_sun_times
from nightowl.scheduler import Scheduler


@click.group()
@click.version_option(version="1.0.0", prog_name="nightowl")
def main():
    """NightOwl - Automatically switch dark/light mode based on sunrise/sunset."""
    pass


@main.command()
@click.option("--foreground", is_flag=True, help="Run in foreground instead of background.")
def start(foreground):
    """Start the automatic dark/light mode scheduler."""
    config = load_config()

    if not config.get("latitude") or not config.get("longitude"):
        click.echo("Location not set. Detecting automatically...")
        try:
            loc = detect_location()
            config["latitude"] = loc["lat"]
            config["longitude"] = loc["lon"]
            save_config(config)
            click.echo(f"Location detected: {loc['lat']:.4f}, {loc['lon']:.4f}")
        except Exception as e:
            click.echo(f"Error detecting location: {e}")
            click.echo("Run 'nightowl set-location' to set manually.")
            sys.exit(1)

    click.echo(f"Location: {config['latitude']:.4f}, {config['longitude']:.4f}")
    click.echo("Starting scheduler...")

    scheduler = Scheduler(config)

    if foreground:
        click.echo("Running in foreground. Press Ctrl+C to stop.")

        def handle_signal(sig, frame):
            click.echo("\nStopping scheduler...")
            scheduler.stop()
            sys.exit(0)

        signal.signal(signal.SIGINT, handle_signal)
        signal.signal(signal.SIGTERM, handle_signal)

        scheduler.start()
        while True:
            time.sleep(1)
    else:
        scheduler.start()
        click.echo("Scheduler started in background.")
        click.echo("Use 'nightowl status' to check current state.")


@main.command("set-location")
@click.option("--lat", type=float, help="Latitude in decimal degrees.")
@click.option("--lon", type=float, help="Longitude in decimal degrees.")
@click.option("--auto", is_flag=True, help="Auto-detect location via IP geolocation.")
def set_location(lat, lon, auto):
    """Set your location for sunrise/sunset calculation."""
    config = load_config()

    if auto:
        click.echo("Detecting location via IP geolocation...")
        try:
            loc = detect_location()
            config["latitude"] = loc["lat"]
            config["longitude"] = loc["lon"]
            save_config(config)
            click.echo(f"Location set to: {loc['lat']:.4f}, {loc['lon']:.4f}")
        except Exception as e:
            click.echo(f"Error detecting location: {e}")
            sys.exit(1)
    elif lat is not None and lon is not None:
        if not validate_coordinates(lat, lon):
            click.echo("Invalid coordinates. Latitude must be -90 to 90, longitude -180 to 180.")
            sys.exit(1)
        config["latitude"] = lat
        config["longitude"] = lon
        save_config(config)
        click.echo(f"Location set to: {lat:.4f}, {lon:.4f}")
    else:
        click.echo("Please provide --lat and --lon, or use --auto for automatic detection.")
        sys.exit(1)


@main.command()
def status():
    """Show current mode, next switch time, and location."""
    config = load_config()

    if not config.get("latitude") or not config.get("longitude"):
        click.echo("Location not configured. Run 'nightowl set-location' first.")
        sys.exit(1)

    lat = config["latitude"]
    lon = config["longitude"]
    offset = config.get("offset_minutes", 0)

    click.echo(f"Location: {lat:.4f}, {lon:.4f}")

    sunrise, sunset = get_sun_times(lat, lon, offset)

    from datetime import datetime
    now = datetime.now(sunrise.tzinfo)

    is_dark = now < sunrise or now >= sunset

    click.echo(f"Current mode: {'Dark' if is_dark else 'Light'}")
    click.echo(f"Sunrise: {sunrise.strftime('%Y-%m-%d %H:%M:%S %Z')}")
    click.echo(f"Sunset:  {sunset.strftime('%Y-%m-%d %H:%M:%S %Z')}")

    if is_dark:
        click.echo(f"Next switch to light: {sunrise.strftime('%H:%M %Z')}")
    else:
        click.echo(f"Next switch to dark: {sunset.strftime('%H:%M %Z')}")

    if config.get("custom_schedule"):
        sched = config["custom_schedule"]
        click.echo(f"Custom schedule: Dark {sched.get('dark_start', 'N/A')} - {sched.get('dark_end', 'N/A')}")


@main.command()
@click.option("--dark-start", help="Dark mode start time (HH:MM).")
@click.option("--dark-end", help="Dark mode end time (HH:MM).")
@click.option("--clear", is_flag=True, help="Clear custom schedule.")
def schedule(dark_start, dark_end, clear):
    """Set or clear custom dark mode schedule (overrides sunrise/sunset)."""
    config = load_config()

    if clear:
        config.pop("custom_schedule", None)
        save_config(config)
        click.echo("Custom schedule cleared. Using sunrise/sunset times.")
        return

    if dark_start and dark_end:
        config["custom_schedule"] = {
            "dark_start": dark_start,
            "dark_end": dark_end,
        }
        save_config(config)
        click.echo(f"Custom schedule set: dark mode {dark_start} - {dark_end}")
    else:
        if config.get("custom_schedule"):
            sched = config["custom_schedule"]
            click.echo(f"Current schedule: dark {sched['dark_start']} - {sched['dark_end']}")
        else:
            click.echo("No custom schedule set. Using sunrise/sunset times.")
        click.echo("Use --dark-start HH:MM --dark-end HH:MM to set.")


if __name__ == "__main__":
    main()
