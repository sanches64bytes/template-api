from datetime import UTC, datetime
from unittest.mock import Mock, create_autospec
from uuid import uuid4

import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from app.errors.task import TaskIsAlreadyCompleted, TaskNotFound
from app.models.task import Task
from app.repositories.task import TaskRepository
from app.schemas.task import InputTask
from app.services.task import TaskService


@pytest.fixture
def repository() -> Mock:
    return create_autospec(TaskRepository, instance=True)


@pytest.fixture
def service(repository: Mock) -> TaskService:
    service = TaskService(Mock(spec=AsyncSession))
    service.task_repository = repository
    return service


@pytest.mark.parametrize("description", ["Descrição", None], ids=["text", "null"])
async def test_create_task(service: TaskService, repository: Mock, description: str | None) -> None:
    payload = InputTask(name="Nova tarefa", description=description)
    saved_task = Task(id=uuid4(), name=payload.name, description=payload.description)
    repository.create.return_value = saved_task

    result = await service.create_task(payload)

    repository.create.assert_awaited_once()
    (task,) = repository.create.await_args.args
    assert isinstance(task, Task)
    assert task.name == payload.name
    assert task.description == payload.description
    assert task.completed_at is None
    assert result is saved_task


async def test_fetch_task(service: TaskService, repository: Mock) -> None:
    task = Task(id=uuid4(), name="Tarefa existente")
    repository.get.return_value = task

    result = await service.fetch_task(task.id)

    repository.get.assert_awaited_once_with(task.id)
    assert result is task


async def test_fetch_missing_task(service: TaskService, repository: Mock) -> None:
    task_id = uuid4()
    repository.get.return_value = None

    with pytest.raises(TaskNotFound):
        await service.fetch_task(task_id)

    repository.get.assert_awaited_once_with(task_id)


async def test_complete_task(service: TaskService, repository: Mock) -> None:
    task = Task(id=uuid4(), name="Tarefa pendente")
    repository.get.return_value = task

    result = await service.complete_task(task.id)

    repository.get.assert_awaited_once_with(task.id)
    repository.update.assert_awaited_once_with(task)
    assert result is task
    assert result.completed_at is not None


async def test_complete_missing_task(service: TaskService, repository: Mock) -> None:
    task_id = uuid4()
    repository.get.return_value = None

    with pytest.raises(TaskNotFound):
        await service.complete_task(task_id)

    repository.get.assert_awaited_once_with(task_id)
    repository.update.assert_not_called()


async def test_complete_already_completed_task(service: TaskService, repository: Mock) -> None:
    completed_at = datetime(2026, 1, 1, tzinfo=UTC)
    task = Task(id=uuid4(), name="Tarefa concluída", completed_at=completed_at)
    repository.get.return_value = task

    with pytest.raises(TaskIsAlreadyCompleted):
        await service.complete_task(task.id)

    repository.get.assert_awaited_once_with(task.id)
    repository.update.assert_not_called()
    assert task.completed_at == completed_at
