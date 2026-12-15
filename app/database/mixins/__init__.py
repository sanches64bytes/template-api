"""Mixins que compartilham campos e comportamentos entre os modelos do banco de dados."""

from .uuid import UUIDMixin
from .soft_delete import SoftDeleteMixin
from .timestamp import TimestampMixin


__all__ = (
    "UUIDMixin",
    "SoftDeleteMixin",
    "TimestampMixin",
)
