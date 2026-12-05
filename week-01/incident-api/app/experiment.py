from pydantic import BaseModel, Field, ValidationError
from typing import Literal

class Incident(BaseModel):
    title: str = Field(min_length=5, max_length=150)
    severity: Literal["LOW", "MEDIUM", "HIGH", "CRITICAL"] 
    assigned_to: str | None = None

try:
    incident = Incident(
        title="Database Failure",
        severity="URGENT"
    )

    print(incident.model_dump())
    print(incident.model_dump_json())
    print(incident.model_json_schema())
except ValidationError as error:
    print("Validation Failed!")
    print(error)