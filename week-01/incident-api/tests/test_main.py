from fastapi.testclient import TestClient
from unittest.mock import patch
from app.main import app

client = TestClient(app)

def test_create_incident_returns_500_on_unexpected_failure():
    payload = {
        "title": "Database connection failure",
        "applications": "Billing API",
        "severity": "HIGH",
        "description": "Unable to connect to the database",
        "reported_by": "Support Team"
    }

    with patch(  # patch() temporarily replaces the actual service method with a simulated one that raises runtime error
        "app.routers.incidents.incident_service.create_incident",
        side_effect=RuntimeError("Database unavailable")
    ):
        response = client.post("/incidents", json=payload)

    assert response.status_code == 500
    assert response.json() == {
        "detail": "An unexpected error occurred while creating the incident"
    }