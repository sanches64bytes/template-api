from uuid import UUID

from fastapi import APIRouter, status

from app.core.i18n import gettext as _
from app.dependencies.database import DatabaseSession
from app.schemas.app import AppErrorSchema
from app.schemas.task import InputTask, ReadTask
from app.services.task import TaskService


router = APIRouter(tags=["task"])


@router.post(
    "/create/",
    response_model=ReadTask,
    status_code=status.HTTP_201_CREATED
)
async def create_task(payload: InputTask, session: DatabaseSession):
    service = TaskService(session)
    instance = await service.create_task(payload)
    await session.commit()
    return instance


@router.get(
    "/{task_id}/",
    status_code=status.HTTP_200_OK,
    response_model=ReadTask,
    responses={
        404: {
            'model': AppErrorSchema,
            'description': _('Tarefa não encotrada.')
        }
    }
)
async def fetch_task(task_id: UUID, session: DatabaseSession):
    service = TaskService(session)
    instance = await service.fetch_task(task_id)
    return instance


@router.get(
    "/{task_id}/complete/",
    status_code=status.HTTP_200_OK,
    response_model=ReadTask,
    responses={
        404: {
            'model': AppErrorSchema,
            'description': _('Tarefa não encotrada.')
        },
        409: {
            'model': AppErrorSchema,
            'description': _('Tarefa já concluida.')
        }
    }
)
async def complete_task(task_id: UUID, session: DatabaseSession):
    service = TaskService(session)
    instance = await service.complete_task(task_id)
    await session.commit()
    return instance