"""Demonstra como implementar um serviço. Pode ser removido ao adaptar o projeto."""

from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Task
from app.schemas.tasks import CreateTaskSchema
from app.repositories import TaskRepository


class TaskService:
    def __init__(self, session: AsyncSession):
        self.task_repository = TaskRepository(session)

    async def create_task(self, task: CreateTaskSchema) -> Task:
        return await self.task_repository.create(
            **task.model_dump()
        )
    
    