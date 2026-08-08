import random
from datetime import datetime

from app import config
from app.schemas import KPISnapshot


class KPIService:
    """Builds the current-shift KPI snapshot.

    Availability, Performance and Quality are rolled first because OEE is
    derived from them (OEE = Availability x Performance x Quality) the same
    way it's calculated on a real line, rather than being its own
    independent random number.
    """

    def get_snapshot(self) -> KPISnapshot:
        availability = round(random.uniform(*config.AVAILABILITY_RANGE), 3)
        performance = round(random.uniform(*config.PERFORMANCE_RANGE), 3)
        quality = round(random.uniform(*config.QUALITY_RANGE), 3)

        oee = round(availability * performance * quality * 100, 1)
        uptime_pct = round(availability * 100, 1)
        reject_rate_pct = round((1 - quality) * 100, 2)

        shift_elapsed = round(random.uniform(*config.SHIFT_ELAPSED_RANGE), 2)
        units_produced = int(config.SHIFT_TARGET_UNITS * shift_elapsed * performance)
        downtime_minutes = int(round((1 - availability) * config.SHIFT_LENGTH_HOURS * 60))

        return KPISnapshot(
            timestamp=datetime.utcnow().isoformat() + "Z",
            units_produced=units_produced,
            shift_target_units=config.SHIFT_TARGET_UNITS,
            machine_uptime_pct=uptime_pct,
            downtime_minutes=downtime_minutes,
            reject_rate_pct=reject_rate_pct,
            oee_pct=oee,
        )
