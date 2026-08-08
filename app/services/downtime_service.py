import random
from datetime import datetime, timedelta

from app import config
from app.schemas import DowntimeEvent


class DowntimeLogService:
    """Builds a short, chronologically-consistent list of downtime events."""

    def get_recent(self, count: int = config.DOWNTIME_EVENT_COUNT) -> list[DowntimeEvent]:
        cursor = datetime.utcnow() - timedelta(minutes=random.randint(*config.DOWNTIME_INITIAL_GAP_MIN))

        events = []
        for _ in range(count):
            duration = random.randint(*config.DOWNTIME_DURATION_MIN)
            start = cursor - timedelta(minutes=duration)

            events.append(
                DowntimeEvent(
                    reason=random.choice(config.DOWNTIME_REASONS),
                    start_time=start.isoformat() + "Z",
                    duration_min=duration,
                )
            )

            cursor = start - timedelta(minutes=random.randint(*config.DOWNTIME_BETWEEN_EVENTS_MIN))

        return events
