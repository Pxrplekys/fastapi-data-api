from fastapi import FastAPI
from app.core.config import settings
from app.api.routes.health import router as health_router
from app.api.routes.companies import router as companies_router

app = FastAPI(title=settings.app_name)

app.include_router(health_router)
app.include_router(companies_router)
