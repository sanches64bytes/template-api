"""Demonstra como implementar um repositório e pode ser removido ao adaptar o projeto."""

from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.task import Task
from .base_repository import BaseRepository, EmptyType, EMPTY


class TaskRepository(BaseRepository[Task, UUID]):
    def __init__(self, session: AsyncSession):
        super().__init__(session, Task)
        
    def create(
        self,
        *,
        name: str,
        description: str | None = None
    ):
        return super().create(
            name=name,
            description=description
        )

    def update(
        self,
        id: UUID,
        *,
        name: str | EmptyType = EMPTY ,
        description: str | None | EmptyType = EMPTY 
    ):
        return super().update(
            id,
            name=name,
            description=description
        )