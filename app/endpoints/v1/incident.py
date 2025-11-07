from fastapi import APIRouter, Depends
from app.endpoints.v1.exceptions import IncidentIsNotFoundException
from app.utils import get_incident_service
from app.domains.incident.service import IncidentService, NotFound
from app.domains.incident.schemas import (
    IncidentCreate,
    IncidentUpdate,
    IncidentOut,
    Status,
)

router = APIRouter(prefix="/incident", tags=["Инциденты"])


@router.post("", response_model=IncidentOut, summary="Создать инцидент")
async def create_incident(
    data: IncidentCreate,
    service: IncidentService = Depends(get_incident_service),
) -> IncidentOut:
    """
    Этот эндпоинт создает инцидент\n
    Поля:
    - `description` — описание проблемы  
    - `status` — статус инцидента (по умолчанию `open`)  
    - `source` — источник (operator, monitoring, user и т.п.)
    """
    return await service.create_incident(data)


@router.get("", response_model=list[IncidentOut], summary="Получить список инцидентов")
async def get_incidents(
    status: Status | None = None,
    service: IncidentService = Depends(get_incident_service),
) -> list[IncidentOut]:
    """
    Возвращает список инцидентов.  
    Можно фильтровать по статусу:
    - `open`
    - `process`
    - `resolve`
    """
    return await service.get_incidents(status)


@router.patch("/{incident_id}", response_model=IncidentOut, summary="Обновить статус инцидента")
async def update_incident(
    incident_id: int,
    data: IncidentUpdate,
    service: IncidentService = Depends(get_incident_service),
) -> IncidentOut:
    '''Этот эндпоинт перезаписывает значение "статус" по id инцидента\n
    - `open`
    - `process`
    - `resolve`
    '''
    try:
        return await service.update_status(incident_id, data.status)
    except NotFound:
        raise IncidentIsNotFoundException()
