from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# store the database file i the project root directory
DATABASE_PATH = Path(__file__).resolve().parent.parent

DATABASE_URL = f"sqlite:///{DATABASE_PATH.as_posix()}/incident.db"

# create the database engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# create session factory
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False
)

# Base class for all database models
class Base(DeclarativeBase):
    pass