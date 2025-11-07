from dataclasses import dataclass
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from app.repositories.incident.models import Incident
from app.domains.incident.schemas import IncidentCreate

@dataclass
class IncidentRepository:
    """Слой работы с БД"""

    session: AsyncSession

    async def create(self, data: IncidentCreate) -> Incident:
        """Создать новый инцидент"""
        incident = Incident(
            description=data.description,
            status=data.status,
            source=data.source,
        )
        self.session.add(incident)
        await self.session.commit()
        await self.session.refresh(incident)
        return incident

    async def get_all(self, status: str | None = None) -> list[Incident]:
        """Получить все инциденты (с фильтром по статусу)"""
        query = select(Incident)
        if status:
            query = query.where(Incident.status == status)
        result = await self.session.execute(query)
        return result.scalars().all()

    async def get(self, incident_id: int) -> Incident | None:
        """Получить инцидент по ID"""
        query = select(Incident).where(Incident.id == incident_id)
        result = await self.session.execute(query)
        return result.scalars().first()

    async def update_status(self, incident_id: int, status: str) -> Incident | None:
        """Обновить статус инцидента"""
        query = (
            update(Incident)
            .where(Incident.id == incident_id)
            .values(status=status)
            .returning(Incident)
        )
        result = await self.session.execute(query)
        incident = result.scalars().first()
        await self.session.commit()
        return incident