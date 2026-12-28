# src\hanneia_core\server\app.py

from fastapi import FastAPI

from hanneia_core.server.lifespan import lifespan
from hanneia_core.server.settings.config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug,
    lifespan=lifespan,
)


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
        "application": settings.app_name,
    }
