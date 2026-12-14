"""Exemplifica como integrar uma rota a um serviço. Pode ser removido ao adaptar o projeto."""

from uuid import UUID
from fastapi import APIRouter, status

from app.dependencies.database import DatabaseSession
from app.schemas.tasks import CreateTaskSchema, ResponseTaskSchema
from app.services.task_service import TaskService
from app.errors.app import AppErrorSchema
    

router = APIRouter(tags=["tasks"])


@router.post(
    "/create/",
    response_model=ResponseTaskSchema,
    status_code=status.HTTP_201_CREATED
)
async def create_task(payload: CreateTaskSchema, session: DatabaseSession):
    service = TaskService(session)
    task = await service.create_task(payload)
    await session.commit()
    return task


@router.get(
    "/{task_id}/",
    response_model=ResponseTaskSchema,
    status_code=status.HTTP_200_OK,
    responses={
        404: {
            'model': AppErrorSchema,
            'description': 'Tarefa não encotrada.'
        }
    }
)
async def fetch_task(task_id: UUID, session: DatabaseSession):
    service = TaskService(session)
    task = await service.fetch_task(task_id)
    return task


@router.post(
    "/{task_id}/complete/",
    response_model=ResponseTaskSchema,
    status_code=status.HTTP_200_OK,
    responses={
        404: {
            'model': AppErrorSchema,
            'description': 'Tarefa não encotrada.'
        },
        409:  {
            'model': AppErrorSchema,
            'description': 'Tarefa já está completa.'
        },
    }
)
async def complete_task(task_id: UUID, session: DatabaseSession):
    service = TaskService(session)
    task = await service.complete_task(task_id)
    await session.commit()
    return task