from pydantic import BaseModel, Field


class TimeResponse(BaseModel):
    """UTC time payload returned by GET /api/time."""

    timestamp: str = Field(
        ...,
        description="Current time in UTC as an ISO 8601 string",
    )


class WorldClockCity(BaseModel):
    """A city clock entry with timezone information."""

    city: str = Field(..., description="City name")
    timezone: str = Field(..., description="IANA timezone identifier")
    current_time: str = Field(
        ..., description="Current local time as ISO 8601 string in that timezone"
    )
    utc_offset: str = Field(
        ..., description="UTC offset as a string (e.g., '+02:00', '-05:00')"
    )
    time_difference_from_utc: str = Field(
        ..., description="Human-readable time difference from UTC (e.g., 'UTC+2')"
    )


class WorldClockResponse(BaseModel):
    """World clock data for multiple cities."""

    timestamp: str = Field(
        ..., description="Current UTC time as an ISO 8601 string"
    )
    cities: list[WorldClockCity] = Field(..., description="List of city clocks")