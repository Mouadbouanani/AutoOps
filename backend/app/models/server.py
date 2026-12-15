from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from backend.app.db.database import Base


class Server(Base):
    __tablename__ = "servers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    ip_address = Column(String(45), unique=True, nullable=False)
    operating_system = Column(String(100), nullable=False)
    environment = Column(String(50), default="development")
    status = Column(String(30), default="unknown")

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
