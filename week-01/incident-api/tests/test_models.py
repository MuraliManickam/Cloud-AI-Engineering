import pytest
from pydantic import ValidationError
from app.models import IncidentCreate

@pytest.mark.parametrize(
    "severity",
    ["LOW", "MEDIUM", "HIGH", "CRITICAL"]
)
def test_valid_incident_severity(severity):
    incident = IncidentCreate(
        title="Database Connection Failure",
        description="Database connectin timedout.",
        severity=severity,
        applications="Payment API",
        reported_by="Support Team"
    )

    assert incident.severity == severity

@pytest.mark.parametrize(
    "severity",
    ["URGENT", "MINOR", "UNKNOWN", ""]
)
def test_invalid_incident_severity(severity):
    with pytest.raises(ValidationError): 
        IncidentCreate(
        title="Database Connection Failure",
        description="Database connectin timedout.",
        severity=severity,
        applications="Billing API",
        reported_by="Support Team"
    )

