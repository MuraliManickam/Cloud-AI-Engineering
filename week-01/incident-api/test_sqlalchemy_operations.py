from app.models import IncidentUpdate
from app.repositories.sqlalchemy_incident_repository import (
    SQLAlchemyIncidentRepository
)

repository = SQLAlchemyIncidentRepository()

# 1. Retrieve all incidents
print("All incidents:", len(repository.get_all()))

# 2. Filter by severity
high_incidents = repository.get_all(severity="HIGH")
print("HIGH severity incidents:", len(high_incidents))

# 3. Update severity
updated = repository.update(1001, IncidentUpdate(severity="CRITICAL"))
print("Updated successful: ", updated)

# 4. Verify updated value
incident = repository.get_by_id(1)
print("Verified severity:", incident.severity if incident else "Not found")

# 5. Delete
deleted = repository.delete(1)
print("Deleted:", deleted)

# 6. Verify deletion
incident = repository.get_by_id(1)
print("Exists after deletion:", incident is not None)
