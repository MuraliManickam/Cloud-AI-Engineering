from app.database import SessionLocal
from app.db_models import IncidentDB

db = SessionLocal()

try:
    incident_id = 1

    incident = (
        db.query(IncidentDB)
        .filter(IncidentDB.id == incident_id)
        .first()
        )

    if incident:
        incident.severity="CRITICAL"
        db.commit()
        db.refresh(incident)

        print("Incident updated successfully!")
        print("ID: ", incident.id)
        print("New severity: ", incident.severity)
    else:
        print("Incident not found!")

finally:
    db.close()