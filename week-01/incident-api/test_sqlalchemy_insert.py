from app.models import IncidentCreate
from app.repositories.sqlalchemy_incident_repository import (
    SQLAlchemyIncidentRepository
)

repository = SQLAlchemyIncidentRepository()

incident = IncidentCreate(
    title="Database connection failure",
    application="Billing API",
    severity="HIGH",
    description="Unable to connect to the database",
    reported_by="Support Team"
)

incident_id = repository.create(incident)

print("Incident created successfully!")
print("Database-generated ID: ", incident_id)