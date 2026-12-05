from datetime import datetime, timezone
from fastapi import FastAPI, status, HTTPException
from app.models import IncidentCreate, IncidentReponse

app = FastAPI(
    title="Incident Mangement API",
    description="Application support and incident management",
    version="1.0.0"
)

# Temporary in-memory storage
incidents: dict[int, IncidentReponse] = {}

# Simple ID generator
next_incident = 1001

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
    
    global next_incident

    incident_response = IncidentReponse(
        **incident.model_dump(),
        incident_id=next_incident,
        status="OPEN",
        created_at=datetime.now(timezone.utc)
    )
    incidents[next_incident]= incident_response
    next_incident +=1

    return incident_response

@app.get(
    "/incidents",
    response_model=list[IncidentReponse])
def get_incidents(severity: str| None=None):
    all_incidents = list(incidents.values())
    if severity:
        all_incidents = [
            incident
            for incident in all_incidents
            if incident.severity == severity
        ]

    return all_incidents

@app.get(
    "/incident/{incident_id}",
    response_model=IncidentReponse
)
def get_incident(incident_id: int): 
    incident = incidents.get(incident_id)
    if incident is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail=f"Incident {incident_id} not found"
        )
    return incident