from uuid import uuid4

import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.task import Task
from app.schemas.task import ReadTask


@pytest.fixture
async def pending_task(session: AsyncSession) -> Task:
    task = Task(name="Tarefa pendente", description="Descrição da tarefa")
    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task


async def test_health(client: AsyncClient) -> None:
    response = await client.get("/health/")

    assert response.status_code == 200


@pytest.mark.parametrize("description", ["Isso é apenas um teste", None], ids=["text", "null"])
async def test_create_task(
    client: AsyncClient, session: AsyncSession, description: str | None
) -> None:
    name = "Tarefa Teste"

    response = await client.post(
        "/v1/tasks/create/", json={"name": name, "description": description}
    )

    assert response.status_code == 201
    task = ReadTask.model_validate(response.json())
    assert task.name == name
    assert task.description == description
    assert task.completed_at is None

    await session.reset()
    fetched = await client.get(f"/v1/tasks/{task.id}/")
    assert fetched.status_code == 200
    assert fetched.json() == response.json()


async def test_fetch_task(client: AsyncClient, pending_task: Task) -> None:
    response = await client.get(f"/v1/tasks/{pending_task.id}/")

    assert response.status_code == 200
    task = ReadTask.model_validate(response.json())
    assert task.id == pending_task.id
    assert task.name == pending_task.name
    assert task.description == pending_task.description
    assert task.completed_at is None
    assert task.created_at == pending_task.created_at
    assert task.updated_at == pending_task.updated_at


@pytest.mark.parametrize("suffix", ["", "complete/"], ids=["fetch", "complete"])
async def test_task_not_found(client: AsyncClient, suffix: str) -> None:
    response = await client.get(f"/v1/tasks/{uuid4()}/{suffix}")

    assert response.status_code == 404
    assert response.json()["error_code"] == "task_not_found"


async def test_complete_task(
    client: AsyncClient, session: AsyncSession, pending_task: Task
) -> None:
    response = await client.get(f"/v1/tasks/{pending_task.id}/complete/")

    assert response.status_code == 200
    task = ReadTask.model_validate(response.json())
    assert task.id == pending_task.id
    assert task.name == pending_task.name
    assert task.description == pending_task.description
    assert task.completed_at is not None

    await session.reset()
    fetched = await client.get(f"/v1/tasks/{task.id}/")
    assert fetched.status_code == 200
    assert fetched.json() == response.json()


async def test_complete_already_completed_task(client: AsyncClient, pending_task: Task) -> None:
    url = f"/v1/tasks/{pending_task.id}/"
    completed = await client.get(f"{url}complete/")
    assert completed.status_code == 200

    response = await client.get(f"{url}complete/")

    assert response.status_code == 409
    assert response.json()["error_code"] == "task_is_already_completed"

    fetched = await client.get(url)
    assert fetched.status_code == 200
    assert fetched.json()["completed_at"] == completed.json()["completed_at"]
