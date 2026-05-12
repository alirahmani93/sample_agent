from pydantic import BaseModel, Field


class TimeResponse(BaseModel):
    """UTC time payload returned by GET /api/time."""

    timestamp: str = Field(
        ...,
        description="Current time in UTC as an ISO 8601 string",
    )
