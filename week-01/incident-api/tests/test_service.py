from unittest.mock import Mock
import pytest
from app.models import IncidentCreate, IncidentReponse
from app.services.incident_service import IncidentService

def test_create_incident_with_mock_repository():

    # Arrange: create a mock repository
    mock_repository = Mock()

    mock_repository.generate_id.return_value = 1001

    service = IncidentService(mock_repository)

    incident = IncidentCreate(
        title = "Database connection failure",
        applications="Billing API",
        severity="HIGH",
        description="Unable to connect to database",
        reported_by="Support Team"
    )

    # Act: create incident
    result = service.create_incident(incident)

    print("Mock repository:", mock_repository)
    print("Generate ID calls:", mock_repository.generate_id.call_count)
    print("Save calls:", mock_repository.save.call_count)
    print("Result:", result)

    # Assert: verify returned incident
    assert isinstance(result, IncidentReponse)
    assert result.incident_id == 1001
    assert result.status == "OPEN"

    # Verify repository interactions
    mock_repository.generate_id.assert_called_once()
    mock_repository.save.assert_called_once_with(result)

def test_create_incident_when_repository_fails():    

    # Arrange
    mock_repository = Mock()
    mock_repository.generate_id.return_value = 2001
    mock_repository.save.side_effect = RuntimeError(
        "Simulated database connection failure"
    )

    service = IncidentService(mock_repository)

    incident = IncidentCreate(
        title="Database connection failure",
        applications="Billing API",
        severity="HIGH",
        description="Unable to connect to the dabase",
        reported_by="Support Team"
    )

    # Act and Assert

    with pytest.raises(
        RuntimeError,
        match="Simulated database connection failure"
    ):
        service.create_incident(incident)

    # Verify interactions
    # mock_repository.generate_id.assert_called_once()
    mock_repository.save.assert_called_once()
    

# def test_service():
#     service = IncidentService(incident_repository)

#     incident_input = IncidentCreate(
#         title="Payment service unavailable",
#         description="Payment service is not responding",
#         severity="CRITICAL",
#         applications="Payment API",
#         reported_by="Support Team"
#     )

#     created = service.create_incident(incident_input)

#     assert created.incident_id == 1001
#     assert created.status == "OPEN"

#     retrieved = service.get_incident_by_id(1001)

#     assert retrieved == created

#     all_incidents = service.get_all_incidents()

#     assert len(all_incidents) == 1

#     print("Service test Passed!")



# if __name__ == "__main__":
    # test_service()