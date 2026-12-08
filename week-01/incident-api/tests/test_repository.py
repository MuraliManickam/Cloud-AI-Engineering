from datetime import datetime, timezone
from app.models import IncidentReponse
import pytest
from app.repositories.incident_repository import (
    InMemoryIncidentRepository
)

@pytest.fixture
def repository():
    return InMemoryIncidentRepository()

def test_repository_starts_empty(repository):
    assert repository.get_all() == []

def test_repository_generates_id(repository):
    assert repository.generate_id() == 1001

def test_repository_generates_sequential_ids(repository):
    first_id = repository.generate_id()
    second_id = repository.generate_id()

    assert first_id == 1001
    assert second_id == 1002

def test_repository_generate_unique_ids(repository):
    first_id = repository.generate_id()
    second_id = repository.generate_id()
    thrird_id = repository.generate_id()

    assert len({first_id, second_id, thrird_id}) == 3 

  
# def test_repository():

#     repository = InMemoryIncidentRepository()
#     incident = IncidentReponse(
#         incident_id=repository.generate_id(),
#         title = "Database Connection Failure",
#         applications="Payment API",
#         severity="CRITICAL",
#         description="Database connection unavailable",
#         reported_by="Support Team",
#         status="OPEN",
#         created_at=datetime.now(timezone.utc)
#     )
#     repository.save(incident)

#     assert len(repository.get_all()) == 1
#     assert repository.get_by_id(1001) == incident
#     assert repository.generate_id() == 1002

#     print("Repository test passed!")

# def test_repository_saves_and_retrieves_incident():
#     repository = InMemoryIncidentRepository()

#     assert repository.get_all() == []
#     assert repository.generate_id() == 1001

# if __name__ == "__main__":
#     # test_repository()
#     test_repository_saves_and_retrieves_incident()