from pydantic import BaseModel


class KPISnapshot(BaseModel):
    timestamp: str
    units_produced: int
    shift_target_units: int
    machine_uptime_pct: float
    downtime_minutes: int
    reject_rate_pct: float
    oee_pct: float


class ProductionHistoryPoint(BaseModel):
    hour: str
    units_produced: int
    target: int


class ProductionHistoryResponse(BaseModel):
    shift: str
    data: list[ProductionHistoryPoint]


class DowntimeEvent(BaseModel):
    reason: str
    start_time: str
    duration_min: int
