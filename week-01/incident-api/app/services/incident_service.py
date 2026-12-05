from datetime import datetime, timezone
from app.models import IncidentCreate, IncidentReponse
from app.repositories.incident_repository import incident_repository
import logging

logger = logging.getLogger(__name__)
class IncidentNotFoundError(Exception):
    pass
class IncidentService:

    def create_incident(self, incident: IncidentCreate) -> IncidentReponse:
        logger.info(
            "Creating incident for application: %s", incident.applications
        )
        incident_response = IncidentReponse(
            **incident.model_dump(),
            incident_id=incident_repository.generate_id(),
            status="OPEN",
            created_at=datetime.now(timezone.utc)
        )

        incident_repository.save(incident_response)
        logger.info(
            "Incident created successfully. ID: %s.",
            incident_response.incident_id
        )
        return incident_response

    def get_all_incidents(self, severity: str | None = None) -> list[IncidentReponse]:
        all_incidents = incident_repository.get_all()

        if severity:
            all_incidents = [
                incident
                for incident in all_incidents
                if incident.severity == severity
            ]

        return all_incidents

    def get_incident_by_id(self, incident_id: int) -> IncidentReponse:
        incident = incident_repository.get_by_id(incident_id)
        if incident is None:
            raise IncidentNotFoundError(
                f"Incident {incident_id} does not exist."
            )
        return incident
    
# create one service instance
incident_service = IncidentService()
    