from pydantic import BaseModel, Field


class ReverseStringResponse(BaseModel):
    """Response containing reversed string."""

    original: str = Field(..., description="Original string provided")
    reversed: str = Field(..., description="Reversed string")
