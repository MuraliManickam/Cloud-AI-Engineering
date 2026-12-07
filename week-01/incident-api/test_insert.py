from app.database import SessionLocal
from app.db_models import IncidentDB

db = SessionLocal()

try:
    incident = IncidentDB(
        title="Payment API Failure",
        application="Payment Service",
        severity="HIGH",
        description="Payment API is returning HTTP 500 errors.",
        reported_by="Murali"
    )

    db.add(incident)
    db.commit()
    db.refresh(incident)

    print("Incident saved successfully!")
    print("Generated ID: ", incident.id)
    print("Incident status: ", incident.status)

finally:
    db.close()