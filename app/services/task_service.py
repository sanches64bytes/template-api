"""Demonstra como implementar um serviço. Pode ser removido ao adaptar o projeto."""

from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Task
from app.schemas.tasks import CreateTaskSchema
from app.repositories import TaskRepository
from app.errors.tasks import (
    TaskNotFound,
    TaskIsAlreadyCompleted
)


class TaskService:
    def __init__(self, session: AsyncSession):
        self.task_repository = TaskRepository(session)

    async def fetch_task(self, task_id: UUID) -> Task:
        task = await self.task_repository.get(task_id)
        if task is None:
            raise TaskNotFound()
        return task
    
    async def create_task(self, schema: CreateTaskSchema) -> Task:
        data = schema.model_dump(exclude_unset=True)
        task = Task(**data)
        return await self.task_repository.create(task)

    async def complete_task(self, task_id: UUID) -> Task:
        task = await self.task_repository.get(task_id)
        if task.is_completed:
            raise TaskIsAlreadyCompleted()
        task.complete()
        await self.task_repository.update(task)
        return task