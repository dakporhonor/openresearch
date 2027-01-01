from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from quisentrax.core.config import get_settings
from quisentrax.core.database import create_database_engine


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    settings = get_settings()

    engine = create_database_engine(str(settings.database_url), debug=settings.debug)

    app.state.engine = engine
    try:
        yield
    finally:
        engine.dispose()
