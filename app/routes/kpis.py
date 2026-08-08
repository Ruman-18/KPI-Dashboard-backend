from fastapi import APIRouter, Depends

from app.schemas import KPISnapshot
from app.services.kpi_service import KPIService

router = APIRouter()
_service = KPIService()


def get_kpi_service() -> KPIService:
    return _service


@router.get("/api/kpis", response_model=KPISnapshot)
def get_kpis(service: KPIService = Depends(get_kpi_service)):
    """Current snapshot of the dashboard's KPIs."""
    return service.get_snapshot()
