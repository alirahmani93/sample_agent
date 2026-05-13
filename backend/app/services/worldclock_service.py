from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from app.schemas.time import WorldClockCity, WorldClockResponse

# Define cities with their timezones
CITIES = [
    ("Tehran", "Asia/Tehran"),
    ("Muscat", "Asia/Muscat"),
    ("Dubai", "Asia/Dubai"),
    ("Istanbul", "Asia/Istanbul"),
    ("Jerusalem", "Asia/Jerusalem"),
    ("Baghdad", "Asia/Baghdad"),
    ("Kuala Lumpur", "Asia/Kuala Lumpur"),
    ("Kuching", "Asia/Kuching"),
    ("New York", "America/New_York"),
    ("Tokyo", "Asia/Tokyo"),
]


def get_time_difference_label(tz_offset_seconds: int) -> str:
    """Convert offset in seconds to human-readable label (e.g., 'UTC+2')."""
    hours = tz_offset_seconds // 3600
    minutes = (tz_offset_seconds % 3600) // 60

    if minutes == 0:
        return f"UTC{hours:+d}" if hours >= 0 else f"UTC{hours}"
    else:
        sign = "+" if hours >= 0 or (hours == 0 and minutes > 0) else "-"
        return f"UTC{sign}{abs(hours)}:{abs(minutes):02d}"


def get_utc_offset_string(tz_offset_seconds: int) -> str:
    """Convert offset in seconds to UTC offset string (e.g., '+02:00')."""
    hours = abs(tz_offset_seconds) // 3600
    minutes = (abs(tz_offset_seconds) % 3600) // 60
    sign = "+" if tz_offset_seconds >= 0 else "-"
    return f"{sign}{hours:02d}:{minutes:02d}"


def get_world_clocks() -> WorldClockResponse:
    """Generate world clock data for multiple cities."""
    utc_now = datetime.now(timezone.utc)
    cities = []

    for city_name, timezone_id in CITIES:
        try:
            tz = ZoneInfo(timezone_id)
            local_time = utc_now.astimezone(tz)

            # Get UTC offset
            utc_offset = local_time.utcoffset()
            if utc_offset is None:
                continue

            offset_seconds = int(utc_offset.total_seconds())

            cities.append(
                WorldClockCity(
                    city=city_name,
                    timezone=timezone_id,
                    current_time=local_time.isoformat(),
                    utc_offset=get_utc_offset_string(offset_seconds),
                    time_difference_from_utc=get_time_difference_label(offset_seconds),
                )
            )
        except Exception:
            # Skip invalid timezones
            continue

    return WorldClockResponse(
        timestamp=utc_now.isoformat(),
        cities=cities,
    )
