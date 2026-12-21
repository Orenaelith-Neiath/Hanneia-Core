# src\hanneia_core\server\lifespan.py

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from hanneia_core.models import ModelClient, get_model
from hanneia_core.server.settings.config import get_settings
from hanneia_core.server.settings.logging import get_logger, setup_logging

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    settings = get_settings()
    setup_logging()

    logger.info(
        "Starting %s in %s mode",
        settings.app_name,
        settings.environment,
    )

    model = get_model()
    model_client = ModelClient(model)

    app.state.settings = settings
    app.state.model_client = model_client

    logger.info("Registered inference model: %s", model.name)

    try:
        yield
    finally:
        await model_client.close()
        logger.info("Shutting down %s", settings.app_name)
