from fastapi import FastAPI

from app.middleware import register_middleware
from app.routes import downtime, kpis, misc, production

app = FastAPI(title="Production KPI Dashboard API")

register_middleware(app)

app.include_router(kpis.router)
app.include_router(production.router)
app.include_router(downtime.router)
app.include_router(misc.router)
