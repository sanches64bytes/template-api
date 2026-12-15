from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.task_repository import TaskRepository
from app.models.task  import Task
from app.schemas.task import InputTask
from app.errors.task import TaskNotFound, TaskIsAlreadyCompleted


class TaskService:
    def __init__(self, session: AsyncSession):
        self.task_repository = TaskRepository(session)
    
    async def create_task(self, task: InputTask) -> Task:
        instance = await self.task_repository.create(Task(**task.model_dump()))
        return instance

    async def fetch_task(self, task_id: UUID) -> Task:
        instance = await self.task_repository.get(task_id)
        if instance is None:
            raise TaskNotFound()
        return instance
    
    async def complete_task(self, task_id: UUID) -> Task:
        instance = await self.fetch_task(task_id)    
        if instance.completed_at is not None:
            raise TaskIsAlreadyCompleted()
        instance.complete()
        await self.task_repository.update(instance)
        return instance