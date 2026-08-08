from fastapi import APIRouter, Depends

from app.schemas import DowntimeEvent
from app.services.downtime_service import DowntimeLogService

router = APIRouter()
_service = DowntimeLogService()


def get_downtime_service() -> DowntimeLogService:
    return _service


@router.get("/api/downtime-log", response_model=list[DowntimeEvent])
def get_downtime_log(service: DowntimeLogService = Depends(get_downtime_service)):
    """Recent downtime events: reason, start time, duration."""
    return service.get_recent()
