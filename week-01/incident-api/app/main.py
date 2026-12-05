from fastapi import FastAPI, status, HTTPException
from app.config import settings
from app.routers.incidents import router as incident_router
from app.logging_config import configure_logging

configure_logging()

app = FastAPI(
    title="Incident Mangement API",
    description="Application support and incident management",
    version="1.0.0",
    debug=settings.debug_mode
)

@app.get("/")
def root():
    return {
        "message": f"{settings.app_name} is running",
        "environment": settings.app_env
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

app.include_router(incident_router)