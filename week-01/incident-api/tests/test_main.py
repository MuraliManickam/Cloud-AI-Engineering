from fastapi.testclient import TestClient
from unittest.mock import Mock
from app.main import app
from app.services.incident_service import get_incident_service

client = TestClient(app)

def test_create_incident_returns_500_on_unexpected_failure():
    mock_service = Mock()
    mock_service.create_incident.side_effect = RuntimeError(
        "Database unavailable"
    )

    def override_incident_service():
        return mock_service

    app.dependency_overrides[get_incident_service] = (
        override_incident_service
    )
    try:
        payload = {
            "title": "Database connection failure",
            "application": "Billing API",
            "severity": "HIGH",
            "description": "Unable to connect to the database",
            "reported_by": "Support Team"
        }

        response = client.post("/incidents", json=payload)

        assert response.status_code == 500
        assert response.json() == {
            "detail": "An unexpected error occurred while creating the incident"
        }

        mock_service.create_incident.assert_called_once()

    finally:
        app.dependency_overrides.pop(get_incident_service, None)