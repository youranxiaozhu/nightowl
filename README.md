# NightOwl

A cross-platform CLI tool that automatically switches your system between dark and light mode based on sunrise and sunset times.

## Features

- **Automatic switching**: Dark mode at sunset, light mode at sunrise
- **Auto-detection**: Detects your location via IP geolocation
- **Cross-platform**: Works on macOS, Windows, and Linux (GNOME)
- **Custom schedules**: Override sunrise/sunset with your own schedule
- **Offset support**: Adjust switch times by a configurable number of minutes
- **Status display**: View current mode, next switch time, and location info

## Installation

### From PyPI (recommended)

```bash
pip install nightowl
```

### From source

```bash
git clone https://github.com/nightowl/nightowl.git
cd nightowl
pip install .
```

### Dependencies

- Python 3.9+
- click (CLI framework)
- requests (HTTP client)
- suntime (sunrise/sunset calculation)
- schedule (background scheduler)
- pyyaml (configuration)

## Quick Start

1. Set your location (auto-detect or manual):

```bash
# Auto-detect via IP
nightowl set-location --auto

# Or set manually
nightowl set-location --lat 40.7128 --lon -74.0060
```

2. Start the scheduler:

```bash
# Run in foreground (Ctrl+C to stop)
nightowl start --foreground

# Or run in background
nightowl start
```

3. Check status:

```bash
nightowl status
```

## Usage

### Commands

#### `nightowl start`

Start the automatic dark/light mode scheduler.

```bash
nightowl start              # Run in background
nightowl start --foreground # Run in foreground (Ctrl+C to stop)
```

#### `nightowl set-location`

Set your location for sunrise/sunset calculation.

```bash
nightowl set-location --auto                  # Auto-detect via IP geolocation
nightowl set-location --lat 40.71 --lon -74.00  # Manual coordinates
```

#### `nightowl status`

Show current mode, next switch time, and location.

```bash
nightowl status
```

Example output:
```
Location: 40.7128, -74.0060
Current mode: Light
Sunrise: 2024-01-15 07:15:00 EST
Sunset:  2024-01-15 16:50:00 EST
Next switch to dark: 16:50 EST
```

#### `nightowl schedule`

Set or clear custom dark mode schedule (overrides sunrise/sunset).

```bash
nightowl schedule --dark-start 19:00 --dark-end 07:00  # Dark 7pm-7am
nightowl schedule --clear                               # Use sunrise/sunset
nightowl schedule                                       # View current schedule
```

### Configuration

Configuration is stored in `~/.nightowl/config.yaml`:

```yaml
latitude: 40.7128
longitude: -74.006
offset_minutes: 30  # Switch 30 minutes after sunset
custom_schedule:
  dark_start: "19:00"
  dark_end: "07:00"
```

## Platform Support

### macOS

Uses `osascript` to toggle dark mode via System Events.

### Windows

Modifies the `AppsUseLightTheme` registry key under `HKCU\Software\Microsoft\Windows\CurrentVersion\Themes\Personalize`.

### Linux

Uses `gsettings` for GNOME desktop environments:

```bash
gsettings set org.gnome.desktop.interface color-scheme 'prefer-dark'
```

For other desktop environments, falls back to `xdg-settings`.

## Examples

### Basic Usage

```bash
# Set location and start
nightowl set-location --auto
nightowl start --foreground
```

### Custom Schedule

```bash
# Dark mode from 7pm to 7am regardless of sunset/sunrise
nightowl schedule --dark-start 19:00 --dark-end 07:00
nightowl start
```

### With Offset

```bash
# Switch 15 minutes after sunset
# (configured in ~/.nightowl/config.yaml)
nightowl start
```

## Development

### Setup

```bash
git clone https://github.com/nightowl/nightowl.git
cd nightowl
pip install -e ".[dev]"
```

### Running Tests

```bash
pytest
```

## License

MIT License - see [LICENSE](LICENSE) for details.
