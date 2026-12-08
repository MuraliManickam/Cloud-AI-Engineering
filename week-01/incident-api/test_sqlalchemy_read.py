from app.repositories.sqlalchemy_incident_repository import (
    SQLAlchemyIncidentRepository
)

repository = SQLAlchemyIncidentRepository()

incidents = repository.get_all()

print("Total Incidents: ", len(incidents))

for incident in incidents:
    print(
        incident.incident_id,
        incident.title,
        incident.application,
        incident.severity,
        incident.status 
    )

    incident = repository.get_by_id(1)

    if incident:
        print("\nIncident found!")
    else:
        print("\nIncident not found!")

