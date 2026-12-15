from fastapi import status

from .app import AppError


class TaskNotFound(AppError):
    status_code = status.HTTP_404_NOT_FOUND
    error_code = "task_not_found"
    detail = "A tarefa solicitada não foi encontrada."


class TaskIsAlreadyCompleted(AppError):
    status_code = status.HTTP_409_CONFLICT
    error_code = "task_is_already_completed"
    detail = "A tarefa já foi concluída."