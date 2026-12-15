from fastapi import status

from app.core.i18n import gettext as _

from .app import AppError


class TaskNotFound(AppError):
    status_code = status.HTTP_404_NOT_FOUND
    error_code = "task_not_found"
    detail = _("A tarefa solicitada não foi encontrada.")


class TaskIsAlreadyCompleted(AppError):
    status_code = status.HTTP_409_CONFLICT
    error_code = "task_is_already_completed"
    detail = _("A tarefa já foi concluída.")
