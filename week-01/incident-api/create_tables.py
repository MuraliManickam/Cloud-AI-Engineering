from app.database import engine, Base
from app.db_models import IncidentDB

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")