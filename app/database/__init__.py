"""Centraliza as configurações do banco de dados."""

from .base import Base
from .session import get_session

__all__ = ("Base", "get_session")
