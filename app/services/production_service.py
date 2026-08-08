import random
from datetime import datetime, timedelta

from app import config
from app.schemas import ProductionHistoryPoint, ProductionHistoryResponse


class ProductionHistoryService:
    """Builds the hourly units-produced series for the current shift."""

    def get_history(self, hours: int = config.PRODUCTION_HISTORY_HOURS) -> ProductionHistoryResponse:
        now = datetime.utcnow().replace(minute=0, second=0, microsecond=0)
        target_per_hour = config.SHIFT_TARGET_UNITS / config.SHIFT_LENGTH_HOURS

        points = []
        for i in range(hours, 0, -1):
            hour_label = (now - timedelta(hours=i)).strftime("%H:00")
            actual = max(0, int(random.gauss(target_per_hour, target_per_hour * config.PRODUCTION_VARIANCE)))
            points.append(
                ProductionHistoryPoint(
                    hour=hour_label,
                    units_produced=actual,
                    target=round(target_per_hour),
                )
            )

        return ProductionHistoryResponse(shift="Current Shift", data=points)
