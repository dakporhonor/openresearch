from fastapi import FastAPI

from .api.lifespan import lifespan
from .core.config import get_settings

settings = get_settings()
app = FastAPI(
    title=settings.app_name,
    description=settings.description,
    version=settings.version,
    lifespan=lifespan,
)


@app.get("/health")
def get_health():
    return {"status": "ok"}
