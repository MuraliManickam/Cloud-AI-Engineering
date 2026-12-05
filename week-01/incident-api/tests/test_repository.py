from datetime import datetime, timezone
from app.models import IncidentReponse
from app.repositories.incident_repository import (
    InMemoryIncidentRepository
)

def test_repository():

    repository = InMemoryIncidentRepository()
    incident = IncidentReponse(
        incident_id=repository.generate_id(),
        title = "Database Connection Failure",
        applications="Payment API",
        severity="CRITICAL",
        description="Database connection unavailable",
        reported_by="Support Team",
        status="OPEN",
        created_at=datetime.now(timezone.utc)
    )
    repository.save(incident)

    assert len(repository.get_all()) == 1
    assert repository.get_by_id(1001) == incident
    assert repository.generate_id() == 1002

    print("Repository test passed!")

if __name__ == "__main__":
    test_repository()