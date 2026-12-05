from app.models import IncidentReponse

class InMemoryIncidentRepository:

    def __init__(self):
        self._incidents: dict[int, IncidentReponse] = {} # underscore in the _incidents indicates that this is intended for internal use within the class
        self._next_id = 1001

    def save(self, incident: IncidentReponse) -> None:
        self._incidents[incident.incident_id] = incident

    def get_all(self) -> list[IncidentReponse]:
        return list(self._incidents.values());

    def get_by_id(self, incident_id: int) -> IncidentReponse | None:
        return self._incidents.get(incident_id)

    def generate_id(self) -> int:
        incident_id = self._next_id
        self._next_id += 1
        return incident_id

incident_repository = InMemoryIncidentRepository()