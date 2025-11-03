from fastapi import FastAPI

from app.api import router as api_router
from app.core.config import settings
from app.core.logging import setup_logging

setup_logging()
app = FastAPI(title="Pyforge API")

app.include_router(api_router)


@app.get("/health", tags=["health"])
async def health_check():
    return {"status": "ok", "app": settings.app_name}
