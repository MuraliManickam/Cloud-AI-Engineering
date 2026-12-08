from typing import Protocol
from app.models import IncidentCreate, IncidentReponse, IncidentUpdate

# A Protocol defines the methods expected from a repository without requiring concrete repositories to inherit from it. This is called structural subtyping.
class IncidentRepository(Protocol):

    def create(self, incident: IncidentCreate) -> IncidentReponse:
        ...

    def get_all(
            self, 
            severity: str | None = None
    ) -> list[IncidentReponse]:
        ...

    def get_by_id(
            self,
            incident_id: int
    ) -> IncidentReponse | None:
        ...

    def save(
            self,
            incident: IncidentReponse
    ) -> None:
        ...

    def generate_id(self) -> int:
        ...

    def update(
            self,
            incident_id: int,
            incident: IncidentUpdate
    ) -> IncidentReponse | None:
        ...

    def delete(self, incident_id: int) -> bool:
        ...