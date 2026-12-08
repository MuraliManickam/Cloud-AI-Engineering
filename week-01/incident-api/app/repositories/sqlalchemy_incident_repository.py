from app.database import SessionLocal
from app.db_models import IncidentDB
from app.models import IncidentCreate, IncidentReponse, IncidentUpdate
from datetime import timezone
from sqlalchemy import select

class SQLAlchemyIncidentRepository:

    def __init__(self):
        self.session_factory = SessionLocal

    def get_session(self):
        return self.session_factory()

    def create(self, incident: IncidentCreate) -> IncidentReponse:
        with self.session_factory.begin() as session:
            db_incident = IncidentDB(**incident.model_dump())

            session.add(db_incident)
            session.flush()

            result = IncidentReponse(
                **incident.model_dump(),
                incident_id = db_incident.id,
                status=db_incident.status,
                created_at=db_incident.created_at
            )

        return result

    def get_all(self, severity: str | None = None) -> list[IncidentReponse]:
        with self.session_factory() as session:
            statement = select(IncidentDB)

            if severity:
                statement = statement.where(
                    IncidentDB.severity == severity
                )
            
            statement = statement.order_by(IncidentDB.id)
            incidents = session.scalars(statement).all()
            return [
                self._to_response(incident)
                for incident in incidents
            ]

    def get_by_id(self, incident_id: int) -> IncidentReponse | None:
        with self.session_factory() as session:
            incident=session.get(IncidentDB, incident_id)
            if incident is None:
                return None
            return self._to_response(incident)

    def update(self, 
               incident_id: int,
               incident: IncidentUpdate) -> IncidentReponse | None:
        
        with self.session_factory.begin() as session:
        
            db_incident = session.get(IncidentDB, incident_id)

            if db_incident is None:
                return None

            update_data = incident.model_dump(exclude_unset=True)

            for field, value in update_data.items():
                setattr(db_incident, field, value)

            session.flush()
            session.refresh(db_incident)

            return IncidentReponse.model_validate(db_incident)

    def delete(self, incident_id: int) -> bool:
        with self.session_factory.begin() as session:
            incident = session.get(IncidentDB, incident_id)

            if incident is None:
                return False
            
            session.delete(incident)

            return True

    def _to_response(self, incident: IncidentDB) -> IncidentReponse:
        created_at = incident.created_at

        if created_at.tzinfo is None:
            created_at = created_at.replace(tzinfo=timezone.utc)

        return IncidentReponse(
            incident_id=incident.id,
            title=incident.title,
            description=incident.description,
            application=incident.application,
            severity=incident.severity,
            reported_by=incident.reported_by,
            status=incident.status,
            created_at=created_at
        )