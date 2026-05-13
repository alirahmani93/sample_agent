from datetime import datetime

import pytz
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_api_time_status_code() -> None:
    response = client.get("/api/time")
    assert response.status_code == 200


def test_api_time_response_schema() -> None:
    response = client.get("/api/time")
    data = response.json()
    assert isinstance(data, dict)
    assert set(data.keys()) == {"timestamp"}
    timestamp = data["timestamp"]
    assert isinstance(timestamp, str)
    normalized = timestamp.replace("Z", "+00:00")
    parsed = datetime.fromisoformat(normalized)
    assert parsed.tzinfo is not None
    assert parsed.utcoffset() is not None
    assert parsed.utcoffset().total_seconds() == 0


def test_worldclock_status_code() -> None:
    response = client.get("/api/worldclock")
    assert response.status_code == 200


def test_worldclock_response_schema() -> None:
    response = client.get("/api/worldclock")
    assert response.status_code == 200
    data = response.json()

    # Check top-level structure
    assert isinstance(data, dict)
    assert "timestamp" in data
    assert "cities" in data
    assert isinstance(data["cities"], list)
    assert len(data["cities"]) > 0


def test_worldclock_contains_required_cities() -> None:
    response = client.get("/api/worldclock")
    data = response.json()
    cities = data["cities"]

    city_names = {city["city"] for city in cities}
    # Check that required cities are present
    assert "New York" in city_names
    assert "London" in city_names or "Tokyo" in city_names  # At least some cities present


def test_worldclock_item_structure() -> None:
    response = client.get("/api/worldclock")
    data = response.json()
    cities = data["cities"]

    # Verify each city item has required fields
    for city in cities:
        assert "city" in city
        assert "timezone" in city
        assert "current_time" in city
        assert "utc_offset" in city
        assert "time_difference_from_utc" in city

        # Verify field types
        assert isinstance(city["city"], str)
        assert isinstance(city["timezone"], str)
        assert isinstance(city["current_time"], str)
        assert isinstance(city["utc_offset"], str)
        assert isinstance(city["time_difference_from_utc"], str)


def test_worldclock_utc_offset_format() -> None:
    response = client.get("/api/worldclock")
    data = response.json()
    cities = data["cities"]

    for city in cities:
        utc_offset = city["utc_offset"]
        # Offset should match pattern like '+05:30' or '-05:00'
        assert utc_offset[0] in ["+", "-"], f"Invalid offset format: {utc_offset}"
        parts = utc_offset[1:].split(":")
        assert len(parts) == 2, f"Invalid offset format: {utc_offset}"


def test_worldclock_time_difference_format() -> None:
    response = client.get("/api/worldclock")
    data = response.json()
    cities = data["cities"]

    for city in cities:
        time_diff = city["time_difference_from_utc"]
        # Should be in format like 'UTC+5', 'UTC-5', 'UTC+5:30'
        assert time_diff.startswith("UTC"), f"Invalid time difference format: {time_diff}"


def test_worldclock_new_york_exists() -> None:
    response = client.get("/api/worldclock")
    data = response.json()
    cities = data["cities"]

    new_york = next((c for c in cities if c["city"] == "New York"), None)
    assert new_york is not None
    # New York is UTC-5 (EST) or UTC-4 (EDT) depending on DST
    assert new_york["utc_offset"] in ["-05:00", "-04:00"]
    assert new_york["time_difference_from_utc"] in ["UTC-5", "UTC-4"]


def test_worldclock_current_time_format() -> None:
    response = client.get("/api/worldclock")
    data = response.json()
    cities = data["cities"]

    for city in cities:
        # Verify ISO 8601 format and that it can be parsed
        current_time = city["current_time"]
        normalized = current_time.replace("Z", "+00:00")
        parsed = datetime.fromisoformat(normalized)

        # Should have timezone info
        assert parsed.tzinfo is not None
        assert parsed.utcoffset() is not None


def test_worldclock_time_is_reasonable() -> None:
    """Verify that returned times are within a reasonable range of now."""
    response = client.get("/api/worldclock")
    data = response.json()
    cities = data["cities"]

    # Get current UTC time
    now_utc = datetime.now(pytz.UTC)

    for city in cities:
        current_time = city["current_time"]
        normalized = current_time.replace("Z", "+00:00")
        parsed = datetime.fromisoformat(normalized)

        # Convert to UTC for comparison
        parsed_utc = parsed.astimezone(pytz.UTC)

        # The time difference should be less than a few seconds
        time_diff = abs((parsed_utc - now_utc).total_seconds())
        assert time_diff < 5, f"Time difference for {city['city']} is too large: {time_diff}s"


def test_worldclock_timestamp_is_utc() -> None:
    """Verify the response timestamp is in UTC."""
    response = client.get("/api/worldclock")
    data = response.json()
    timestamp = data["timestamp"]

    # Parse and verify it's UTC
    normalized = timestamp.replace("Z", "+00:00")
    parsed = datetime.fromisoformat(normalized)
    assert parsed.tzinfo is not None
    assert parsed.utcoffset().total_seconds() == 0


def test_reverse_string_endpoint() -> None:
    response = client.get("/api/reverse/hello")
    assert response.status_code == 200
    data = response.json()
    assert data["original"] == "hello"
    assert data["reversed"] == "olleh"


def test_reverse_string_empty() -> None:
    response = client.get("/api/reverse/")
    assert response.status_code == 404


def test_reverse_string_with_spaces() -> None:
    response = client.get("/api/reverse/hello%20world")
    assert response.status_code == 200
    data = response.json()
    assert data["original"] == "hello world"
    assert data["reversed"] == "dlrow olleh"
