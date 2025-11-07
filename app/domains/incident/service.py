from dataclasses import dataclass
from app.repositories.incident.repository import IncidentRepository
from app.domains.incident.schemas import IncidentCreate, IncidentOut


class NotFound(Exception):
    """Ошибка, если инцидент не найден"""
    pass

@dataclass
class IncidentService:

    repo: IncidentRepository

    async def create_incident(self, data: IncidentCreate) -> IncidentOut:
        """Создать новый инцидент"""
        incident = await self.repo.create(data)
        return IncidentOut.from_model(incident)

    async def get_incidents(self, status: str | None = None) -> list[IncidentOut]:
        """Получить список инцидентов с фильтрацией по статусу"""
        incidents = await self.repo.get_all(status)
        return [IncidentOut.from_model(x) for x in incidents]

    async def update_status(self, incident_id: int, status: str) -> IncidentOut:
        """Обновить статус инцидента по ID"""
        incident = await self.repo.get(incident_id)
        if not incident:
            raise NotFound

        updated = await self.repo.update_status(incident_id, status)
        return IncidentOut.from_model(updated)