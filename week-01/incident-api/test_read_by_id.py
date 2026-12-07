from app.database import SessionLocal
from app.db_models import IncidentDB

db = SessionLocal()

try:
    incident_id = 10
    incident = (
        db.query(IncidentDB)
        .filter(IncidentDB.id == incident_id)
        .first()
    )

    if incident:
        print("Incident found!")
        print("ID: ", incident.id)
        print("Title: ", incident.title)
        print("Application: ", incident.application)
        print("Severity: ", incident.severity)
        print("Status: ", incident.status)
        print("Reported By: ", incident.reported_by)
    else:
        print("Incident not found!")

finally:
    db.close()