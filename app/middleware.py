from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import config


def register_middleware(app: FastAPI) -> None:
    """Wire up CORS so the frontend can call this API from a local dev server."""
    app.add_middleware(
        CORSMiddleware,
        allow_origins=config.CORS_ALLOW_ORIGINS,
        allow_methods=config.CORS_ALLOW_METHODS,
        allow_headers=config.CORS_ALLOW_HEADERS,
    )
