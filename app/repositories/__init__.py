"""Repositórios que gerenciam as operações CRUD das entidades do banco de dados."""

from .base import BaseRepository
from .task_repository import TaskRepository


__all__ = (
    "BaseRepository",
    "TaskRepository"
)