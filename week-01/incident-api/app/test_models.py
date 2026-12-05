from datetime import datetime, timezone
from app.models import IncidentCreate, IncidentReponse

# Step 1: Simulate Incident Submission
incindent_input = IncidentCreate(
    title="Database connection failure!",
    applications="Payment API",
    severity="CRITICAL",
    description="Database connections are timing out.",
    reported_by="Support Team"
)

# Step 2: Simulate server-generated response
incident_response = IncidentReponse(
    **incindent_input.model_dump(), # unpacks dictionary
    incident_id=1001,
    status = "OPEN",
    created_at = datetime.now(timezone.utc)
)

print("Incident successfully crreated!")
print(incident_response.model_dump())