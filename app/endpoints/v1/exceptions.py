from dataclasses import dataclass
from fastapi import status
from app.base_exception import BaseAppException


@dataclass(kw_only=True)
class IncidentIsNotFoundException(BaseAppException):

    status_code: int = status.HTTP_404_NOT_FOUND
    detail: str = "Инцидент не найден"
