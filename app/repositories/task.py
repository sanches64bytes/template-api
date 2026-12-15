from uuid import UUID

from app.models import Task

from .base import BaseRepository


class TaskRepository(BaseRepository[Task, UUID]):
    model = Task
