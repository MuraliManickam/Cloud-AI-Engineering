from datetime import datetime, timezone
import logging

from app.models import IncidentCreate, IncidentReponse, IncidentUpdate
from app.repositories.interfaces import IncidentRepository
from app.repositories.sqlalchemy_incident_repository import (
    SQLAlchemyIncidentRepository
)

logger = logging.getLogger(__name__)
class IncidentNotFoundError(Exception):
    pass
class IncidentService:

    def __init__(self, repository: IncidentRepository):
        self.repository = repository

    def create_incident(self, incident: IncidentCreate) -> IncidentReponse:
        logger.info(
            "Creating incident for application: %s", incident.application
        )
        return self.repository.create(incident)
        # incident_response = IncidentReponse(
        #     **incident.model_dump(),
        #     incident_id=self.repository.generate_id(),
        #     status="OPEN",
        #     created_at=datetime.now(timezone.utc)
        # )

        # self.repository.save(incident_response)
        # logger.info(
        #     "Incident created successfully. ID: %s.",
        #     incident_response.incident_id
        # )
        # return incident_response

    def get_all_incidents(self, severity: str | None = None) -> list[IncidentReponse]:
        all_incidents = self.repository.get_all()

        if severity:
            all_incidents = [
                incident
                for incident in all_incidents
                if incident.severity == severity
            ]

        return all_incidents

    def get_incident_by_id(self, incident_id: int) -> IncidentReponse:
        incident = self.repository.get_by_id(incident_id)
        if incident is None:
            raise IncidentNotFoundError(
                f"Incident {incident_id} does not exist."
            )
        return incident

    def update_incident(
            self,
            incident_id: int,
            incident: IncidentUpdate
    ) -> IncidentReponse | None:
        return self.repository.update(incident_id, incident)

    def delete_incident(
            self,
            incident_id: int
    ) -> bool:
        return self.repository.delete(incident_id)
# create one service instance
def get_incident_service() -> IncidentService:
    repository = SQLAlchemyIncidentRepository()
    return IncidentService(repository)
    