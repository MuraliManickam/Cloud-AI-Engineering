from datetime import datetime, timezone
from fastapi import FastAPI, status
from app.models import IncidentCreate, IncidentReponse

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

@app.post(
    "/incidents",
    response_model=IncidentReponse,
    status_code= status.HTTP_201_CREATED
)
def create_incident(incident: IncidentCreate):
    incident_response = IncidentReponse(
        **incident.model_dump(),
        incident_id=1001,
        status="OPEN",
        created_at=datetime.now(timezone.utc)
    )
    return incident_response