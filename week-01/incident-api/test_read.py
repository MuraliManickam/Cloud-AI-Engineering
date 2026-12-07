from app.database import SessionLocal
from app.db_models import IncidentDB

db = SessionLocal()

try:
    incidents = db.query(IncidentDB).all()

    print("Total incidents: ", len(incidents))

    for incident in incidents:
        print('---------------------------------------')
        print("ID: ", incident.id)
        print("Title: ", incident.title)
        print("Application: ", incident.application)
        print("Severity: ", incident.severity)
        print("Status: ", incident.status)
finally:
    db.close()