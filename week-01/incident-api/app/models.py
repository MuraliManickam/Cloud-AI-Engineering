from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Literal

# Defines and validates incident information submitted by a user
class IncidentCreate(BaseModel):
    title: str = Field(min_length=5, max_length=150)
    application: str = Field(min_length=2, max_length=100)
    severity: Literal["LOW", "MEDIUM", "HIGH", "CRITICAL"]
    description: str = Field(min_length=10, max_length=2000)
    reported_by: str = Field(min_length=2, max_length=100)

# Extends the input model (IncidentCreate) with server generated information
class IncidentReponse(IncidentCreate):
    model_config = ConfigDict(from_attributes=True, validate_by_name=True, validate_by_alias=True)
    incident_id: int = Field(validation_alias="id")
    status: Literal["OPEN", "IN_PROGRESS", "RESOLVED"] = "OPEN"
    created_at: datetime

class IncidentUpdate(BaseModel):
    title: str | None = None
    status: str | None = None
