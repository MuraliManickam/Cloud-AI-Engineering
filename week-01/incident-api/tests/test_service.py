from unittest.mock import Mock
from datetime import datetime, timezone
import pytest
from app.models import IncidentCreate, IncidentReponse, IncidentUpdate
from app.services.incident_service import IncidentService

def test_create_incident_with_mock_repository():

    # Arrange: create a mock repository
    mock_repository = Mock()

    incident = IncidentCreate(
        title = "Database connection failure",
        application="Billing API",
        severity="HIGH",
        description="Unable to connect to database",
        reported_by="Support Team"
    )

    expected_result = IncidentReponse(
        incident_id=1001,
        title="Database connection failure",
        application="Billing API",
        severity="HIGH",
        description="Unable to connect to database",
        reported_by="Support Team",
        status="OPEN",
        created_at=datetime.now(timezone.utc)
    )

    mock_repository.create.return_value = expected_result
    service = IncidentService(mock_repository)

    # Act: create incident
    result = service.create_incident(incident)
    print("Result:", repr(result))
    print("Expected:", repr(expected_result))
    print("Same object:", result is expected_result)
    print("Result type:", type(result))
    print("Expected type:", type(expected_result))
    print("Mock calls:", mock_repository.mock_calls)

    # Assert: verify returned incident
    assert isinstance(result, IncidentReponse)
    assert result == expected_result

    # Verify repository interactions
    mock_repository.create.assert_called_once_with(incident)

def test_create_incident_when_repository_fails():    

    # Arrange
    mock_repository = Mock()
    mock_repository.create.side_effect = RuntimeError(
        "Simulated database connection failure"
    )

    service = IncidentService(mock_repository)

    incident = IncidentCreate(
        title="Database connection failure",
        application="Billing API",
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
    mock_repository.create.assert_called_once_with(incident)
    
def test_update_incident_with_mock_repository():

    # Arrange: create a mock repository
    mock_repository = Mock()

    incident = IncidentUpdate(
        title = "Database connection failure",
        status="IN_PROGRESS"
    )

    expected_result = IncidentReponse(
        incident_id=1001,
        title="Database connection failure",
        application="Billing API",
        severity="HIGH",
        description="Unable to connect to database",
        reported_by="Support Team",
        status="IN_PROGRESS",
        created_at=datetime.now(timezone.utc)
    )

    mock_repository.update.return_value = expected_result
    service = IncidentService(mock_repository)

    # Act: create incident
    result = service.update_incident(1001, incident)

    # Assert: verify returned incident
    assert isinstance(result, IncidentReponse)
    assert result == expected_result

    # Verify repository interactions
    mock_repository.update.assert_called_once_with(1001, incident)


def test_update_nonexisting_incident_with_mock_repository():

    # Arrange: create a mock repository
    mock_repository = Mock()

    incident = IncidentUpdate(
        title = "Database connection failure",
        status="IN_PROGRESS"
    )

    expected_result = None

    mock_repository.update.return_value = expected_result
    service = IncidentService(mock_repository)

    # Act: create incident
    result = service.update_incident(1001, incident)

    # Assert: verify returned incident
    assert result == expected_result

    # Verify repository interactions
    mock_repository.update.assert_called_once_with(1001, incident)

def test_delete_incident():
    mock_repository = Mock()
    mock_repository.delete.return_value = True

    service = IncidentService(mock_repository)
    result = service.delete_incident(1001)

    assert result is True
    mock_repository.delete.assert_called_once_with(1001)

def test_delete_incident_not_found():
    mock_repository = Mock()
    mock_repository.delete.return_value = False
    service = IncidentService(mock_repository)
    result = service.delete_incident(9999)
    assert result is False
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