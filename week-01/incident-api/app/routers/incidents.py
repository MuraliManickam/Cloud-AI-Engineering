from fastapi import APIRouter, HTTPException, status, Depends
from app.models import IncidentCreate, IncidentReponse, IncidentUpdate
import logging
from app.services.incident_service import (
    IncidentService,
    IncidentNotFoundError,
    get_incident_service
)

logger = logging.getLogger(__name__)
router = APIRouter(
    prefix="/incidents",
    tags = ["Incidents"]
)

@router.post("", response_model=IncidentReponse, status_code=status.HTTP_201_CREATED)
def create_incident(incident: IncidentCreate,
                    service: IncidentService = Depends(get_incident_service)):
    try:
        return service.create_incident(incident)
    except Exception:
        logger.exception("Unexpected error while creating incident")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred while creating the incident"
        )
    
@router.get("", response_model=list[IncidentReponse])
def get_incidents(
    severity: str | None = None,
    service: IncidentService = Depends(get_incident_service)):
    return service.get_all_incidents(severity)

@router.get("/{incident_id}", response_model=IncidentReponse)
def get_incident(
    incident_id: int,
    service: IncidentService = Depends(get_incident_service)):
    try:
        return service.get_incident_by_id(incident_id)

    except IncidentNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Incidnt {incident_id} not found"
        )

@router.patch("/{incident_id}", response_model=IncidentReponse)
def update_incident(
    incident_id: int,
    incident: IncidentUpdate,
    service: IncidentService = Depends(get_incident_service)
):
    updated_incident = service.update_incident(
        incident_id,
        incident
    )

    if updated_incident is None:
        raise HTTPException(
            status_code=404,
            detail="Incident Not Found!"
        )

    return updated_incident

@router.delete("/{incident_id}")
def delete_incident(
    incident_id: int,
    service: IncidentService = Depends(get_incident_service)
):
    deleted = service.delete_incident(incident_id)
    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Incident not found!"
        )

    return {
        "message": "Incident deleted successfully!",
        "incident_id": incident_id
    }