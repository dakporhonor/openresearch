from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from quisentrax.core.database import create_database_engine

from ..core.config import get_settings


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    settings = get_settings()

    engine = create_database_engine(settings.database_url, debug=settings.debug)

    app.state.engine = engine
    try:
        yield
    finally:
        engine.dispose()
