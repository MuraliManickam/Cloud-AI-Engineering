from app.models import IncidentCreate
from app.services.incident_service import IncidentService

def test_service():
    service = IncidentService()

    incident_input = IncidentCreate(
        title="Payment service unavailable",
        description="Payment service is not responding",
        severity="CRITICAL",
        applications="Payment API",
        reported_by="Support Team"
    )

    created = service.create_incident(incident_input)

    assert created.incident_id == 1001
    assert created.status == "OPEN"

    retrieved = service.get_incident_by_id(1001)

    assert retrieved == created

    all_incidents = service.get_all_incidents()

    assert len(all_incidents) == 1

    print("Service test Passed!")

if __name__ == "__main__":
    test_service()