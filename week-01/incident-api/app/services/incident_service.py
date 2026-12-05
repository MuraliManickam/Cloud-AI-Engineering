from datetime import datetime, timezone
from app.models import IncidentCreate, IncidentReponse
from app.repositories.incident_repository import incident_repository

class IncidentService:

    def create_incident(self, incident: IncidentCreate) -> IncidentReponse:
        incident_response = IncidentReponse(
            **incident.model_dump(),
            incident_id=incident_repository.generate_id(),
            status="OPEN",
            created_at=datetime.now(timezone.utc)
        )

        incident_repository.save(incident_response)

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

    def get_incident_by_id(self, incident_id: int) -> IncidentReponse | None:
        return incident_repository.get_by_id(incident_id)

# create one service instance
incident_service = IncidentService()
    