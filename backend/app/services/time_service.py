from datetime import datetime, timezone


def utc_now_iso() -> str:
    """Return the current UTC instant as an ISO 8601 string."""
    return datetime.now(timezone.utc).isoformat()
