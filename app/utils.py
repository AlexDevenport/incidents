from app.database import async_session_maker
from app.repositories.incident.repository import IncidentRepository
from app.domains.incident.service import IncidentService


# Генератор для сессии БД
async def get_async_session():
    async with async_session_maker() as session:
        yield session

# Экземпляр IncidentService
async def get_incident_service():
    async with async_session_maker() as session:
        repo = IncidentRepository(session)
        service = IncidentService(repo)
        yield service
