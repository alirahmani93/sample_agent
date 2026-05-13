from fastapi import APIRouter

from app.schemas.time import TimeResponse, WorldClockResponse
from app.schemas.strings import ReverseStringResponse
from app.services import time_service
from app.services import string_service
from app.services import worldclock_service

router = APIRouter(prefix="/api", tags=["time"])


@router.get("/time", response_model=TimeResponse)
async def get_utc_time() -> TimeResponse:
    return TimeResponse(timestamp=time_service.utc_now_iso())


@router.get("/worldclock", response_model=WorldClockResponse)
async def get_world_clocks() -> WorldClockResponse:
    return worldclock_service.get_world_clocks()


@router.get("/reverse/{text}", response_model=ReverseStringResponse)
async def reverse_text(text: str) -> ReverseStringResponse:
    return ReverseStringResponse(
        original=text,
        reversed=string_service.reverse_string(text),
    )
