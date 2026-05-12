from fastapi import APIRouter

from app.schemas.time import TimeResponse
from app.services import time_service

router = APIRouter(prefix="/api", tags=["time"])


@router.get("/time", response_model=TimeResponse)
async def get_utc_time() -> TimeResponse:
    return TimeResponse(timestamp=time_service.utc_now_iso())
