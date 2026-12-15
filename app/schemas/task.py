from uuid import UUID
from datetime import datetime
from pydantic import BaseModel


class InputTask(BaseModel):
    name: str
    description: str | None


class ReadTask(BaseModel):
    id: UUID
    name: str
    description: str | None
    completed_at: datetime | None
    updated_at: datetime
    created_at: datetime