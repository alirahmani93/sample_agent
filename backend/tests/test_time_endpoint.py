from datetime import datetime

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
