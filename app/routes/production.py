from fastapi import APIRouter, Depends

from app.schemas import ProductionHistoryResponse
from app.services.production_service import ProductionHistoryService

router = APIRouter()
_service = ProductionHistoryService()


def get_production_service() -> ProductionHistoryService:
    return _service


@router.get("/api/production-history", response_model=ProductionHistoryResponse)
def get_production_history(service: ProductionHistoryService = Depends(get_production_service)):
    """Hourly units-produced time series for the current shift."""
    return service.get_history()
