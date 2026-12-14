"""Demonstra como definir um schema. Pode ser removido ao adaptar o projeto."""

from uuid import UUID
from datetime import datetime
from pydantic import BaseModel


class CreateTaskSchema(BaseModel):
    name: str
    description: str | None


class ResponseTaskSchema(BaseModel):
    id: UUID
    name: str
    description: str
    completed_at: datetime | None
    updated_at: datetime
    created_at: datetime