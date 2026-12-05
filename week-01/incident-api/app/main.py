from fastapi import FastAPI, status, HTTPException

from app.routers.incidents import router as incident_router

app = FastAPI(
    title="Incident Mangement API",
    description="Application support and incident management",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Incident Management API is running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

app.include_router(incident_router)