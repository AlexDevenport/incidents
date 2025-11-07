from pydantic import BaseModel
from datetime import datetime
from enum import StrEnum, auto

from app.repositories.incident.models import Incident


# для типизации статусов
class Status(StrEnum):
    open = auto()
    process = auto()
    resolve = auto()


# для типизации источников
class Source(StrEnum):
    operator = auto()
    monitoring = auto()
    partner = auto()
    user = auto()
    billing = auto()
    system = auto()

class IncidentCreate(BaseModel):
    description: str
    status: Status = Status.open
    source: Source


class IncidentUpdate(BaseModel):
    status: Status


class IncidentOut(BaseModel):
    id: int
    description: str
    status: Status
    source: Source
    created_at: datetime

    @staticmethod
    def from_model(obj: Incident) -> "IncidentOut":
        return IncidentOut(
            id=obj.id,
            description=obj.description,
            status=obj.status,
            source=obj.source,
            created_at=obj.created_at,
        )

    class Config:
        from_attributes = True