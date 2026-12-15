"""Mixins que compartilham campos e comportamentos entre os modelos do banco de dados."""

from .soft_delete import SoftDeleteMixin
from .timestamp import TimestampMixin
from .uuid import UUIDMixin

__all__ = (
    "UUIDMixin",
    "SoftDeleteMixin",
    "TimestampMixin",
)
