"""Demonstra como definir uma exceção personalizada. Pode ser removido ao adaptar o projeto."""

from fastapi import status

from .app import AppError


class TaskNotFound(AppError):
    status_code = status.HTTP_404_NOT_FOUND
    error_code = "task_not_found"
    message = "Tarefa não encontrada."


class TaskIsAlreadyCompleted(AppError):
    status_code = status.HTTP_400_BAD_REQUEST
    error_code = "task_is_alread_completed"
    message = "Esta tarefa já foi concluída."