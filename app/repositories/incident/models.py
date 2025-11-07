from datetime import datetime
from app.database import Base
from sqlalchemy import Column, DateTime, Integer, String

# закинуть в репозиторий
class Incident(Base):
    __tablename__ = 'incidents'

    id = Column(Integer, primary_key=True, nullable=False)
    description = Column(String, nullable=False)
    status = Column(String, nullable=False, default="open")
    source = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)