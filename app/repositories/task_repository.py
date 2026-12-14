"""Demonstra como implementar um repositório e pode ser removido ao adaptar o projeto."""

from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.task import Task
from .base_repository import BaseRepository, EmptyType, EMPTY


class TaskRepository(BaseRepository[Task, UUID]):
    def __init__(self, session: AsyncSession):
        super().__init__(session, Task)