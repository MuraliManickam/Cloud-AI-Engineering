from fastapi import APIRouter, HTTPException, status
from app.models import IncidentCreate, IncidentReponse

from app.services.incident_service import incident_service

router = APIRouter(
    prefix="/incidents",
    tags = ["Incidents"]
)

@router.post("", response_model=IncidentReponse, status_code=status.HTTP_201_CREATED)
def create_incident(incident: IncidentCreate):
    return incident_service.create_incident(incident)

@router.get("", response_model=list[IncidentReponse])
def get_incidents(severity: str | None = None):
    return incident_service.get_all_incidents(severity)

@router.get("/{incident_id}", response_model=IncidentReponse)
def get_incident(incident_id: int):
    incident = incident_service.get_incident_by_id(incident_id)
    if incident is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Incidnt {incident_id} not found"
        )

    return incident