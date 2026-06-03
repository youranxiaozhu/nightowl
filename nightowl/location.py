"""Location detection via IP geolocation or manual coordinates."""

import requests


IP_API_URL = "http://ip-api.com/json/"


def detect_location():
    """Auto-detect location via IP geolocation API (ip-api.com).

    Returns:
        dict with 'lat' and 'lon' keys.

    Raises:
        RuntimeError: If the API request fails or returns invalid data.
    """
    try:
        resp = requests.get(IP_API_URL, timeout=10)
        resp.raise_for_status()
        data = resp.json()

        if data.get("status") != "success":
            raise RuntimeError(f"Geolocation API error: {data.get('message', 'Unknown error')}")

        lat = data.get("lat")
        lon = data.get("lon")

        if lat is None or lon is None:
            raise RuntimeError("Geolocation API did not return coordinates.")

        return {"lat": float(lat), "lon": float(lon)}
    except requests.RequestException as e:
        raise RuntimeError(f"Failed to detect location: {e}")


def validate_coordinates(lat, lon):
    """Validate latitude and longitude values.

    Args:
        lat: Latitude (-90 to 90).
        lon: Longitude (-180 to 180).

    Returns:
        True if valid, False otherwise.
    """
    return -90 <= lat <= 90 and -180 <= lon <= 180
