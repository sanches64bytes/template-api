"""Exemplifica como integrar uma rota a um serviço. Pode ser removido ao adaptar o projeto."""

from fastapi import APIRouter, status
from app.dependencies.database import DatabaseSession
from app.schemas.tasks import CreateTaskSchema, ResponseTaskSchema
from app.services.task_service import TaskService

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