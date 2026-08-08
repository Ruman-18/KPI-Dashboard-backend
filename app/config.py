# Constants and tunable ranges for the mock data generators.
# Nothing in here talks to FastAPI — keep this file dependency-free so it
# can be imported from anywhere (services, tests, scripts) without pulling
# in the web framework.

# Shift target
SHIFT_TARGET_UNITS = 1200
SHIFT_LENGTH_HOURS = 8

# Ranges used when rolling a random KPI snapshot
AVAILABILITY_RANGE = (0.82, 0.98)
PERFORMANCE_RANGE = (0.80, 0.97)
QUALITY_RANGE = (0.93, 0.995)
SHIFT_ELAPSED_RANGE = (0.55, 0.90)

# Production history
PRODUCTION_HISTORY_HOURS = 10
PRODUCTION_VARIANCE = 0.15  # stdev as a fraction of the hourly target

# Downtime log
DOWNTIME_EVENT_COUNT = 6
DOWNTIME_INITIAL_GAP_MIN = (10, 40)     # how far back the most recent event started
DOWNTIME_DURATION_MIN = (3, 45)
DOWNTIME_BETWEEN_EVENTS_MIN = (15, 90)

DOWNTIME_REASONS = [
    "Changeover",
    "Material Jam",
    "Planned Maintenance",
    "Sensor Fault",
    "Operator Break",
    "Quality Hold",
]

# CORS
CORS_ALLOW_ORIGINS = ["*"]
CORS_ALLOW_METHODS = ["*"]
CORS_ALLOW_HEADERS = ["*"]
