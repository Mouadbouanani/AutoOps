from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class ServerCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    ip_address: str
    operating_system: str
    environment: str = "development"


class ServerUpdate(BaseModel):
    name: str | None = None
    operating_system: str | None = None
    environment: str | None = None
    status: str | None = None


class ServerResponse(BaseModel):
    id: int
    name: str
    ip_address: str
    operating_system: str
    environment: str
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
