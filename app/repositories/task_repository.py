from uuid import UUID

from app.models import Task
from .base_repository import BaseRepository


class TaskRepository(BaseRepository[Task, UUID]):
    model = Task