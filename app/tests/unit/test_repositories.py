from uuid import UUID, uuid4

import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.task import Task
from app.repositories.task import TaskRepository


@pytest.fixture
def repository(session: AsyncSession) -> TaskRepository:
    return TaskRepository(session)


async def test_create_task(repository: TaskRepository, session: AsyncSession) -> None:
    task = await repository.create(Task(name="Nova tarefa", description="Descrição"))

    assert isinstance(task.id, UUID)
    assert task.created_at is not None
    assert task.updated_at is not None

    session.expunge(task)
    saved = await session.get(Task, task.id)

    assert saved is not None
    assert saved.name == "Nova tarefa"
    assert saved.description == "Descrição"
    assert saved.completed_at is None


async def test_get_task(repository: TaskRepository, session: AsyncSession) -> None:
    task = Task(name="Tarefa existente")
    session.add(task)
    await session.flush()
    session.expunge(task)

    found = await repository.get(task.id)

    assert found is not None
    assert found.id == task.id
    assert found.name == task.name


async def test_get_missing_task(repository: TaskRepository) -> None:
    assert await repository.get(uuid4()) is None


async def test_list_tasks(repository: TaskRepository, session: AsyncSession) -> None:
    first = Task(name="Primeira tarefa")
    second = Task(name="Segunda tarefa")
    session.add_all([first, second])
    await session.flush()

    tasks = await repository.list()

    assert {task.id: task.name for task in tasks} == {
        first.id: first.name,
        second.id: second.name,
    }


async def test_list_tasks_when_empty(repository: TaskRepository) -> None:
    assert not await repository.list()


async def test_update_task(repository: TaskRepository, session: AsyncSession) -> None:
    task = Task(name="Nome original", description="Descrição original")
    session.add(task)
    await session.flush()

    updated = await repository.update(task, name="Nome atualizado", description=None)

    assert updated is task
    session.expunge(task)
    saved = await session.get(Task, task.id)

    assert saved is not None
    assert saved.name == "Nome atualizado"
    assert saved.description is None


async def test_delete_task(repository: TaskRepository, session: AsyncSession) -> None:
    task = Task(name="Tarefa para excluir")
    other_task = Task(name="Outra tarefa")
    session.add_all([task, other_task])
    await session.flush()
    session.expunge(other_task)

    await repository.delete(task)

    assert await session.get(Task, task.id) is None
    assert await session.get(Task, other_task.id) is not None
