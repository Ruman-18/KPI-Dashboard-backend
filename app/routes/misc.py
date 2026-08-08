from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def root():
    return {
        "message": "Production KPI Dashboard API",
        "endpoints": ["/api/kpis", "/api/production-history", "/api/downtime-log"],
    }
