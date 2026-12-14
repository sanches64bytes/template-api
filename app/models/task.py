"""Demonstra como definir um modelo e pode ser removido ao adaptar o projeto."""

from datetime import datetime, UTC

from sqlalchemy import String, Text, DateTime
from sqlalchemy.orm import MappedColumn, mapped_column

from app.database.base import Base
from app.database.mixins import UUIDMixin, TimestampMixin


class Task(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "tasks"

    name: MappedColumn[str] = mapped_column(String(256), nullable=False)
    description: MappedColumn[str] = mapped_column(Text(), nullable=True)
    completed_at: MappedColumn[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        default=None
    )

    @property
    def is_completed(self) -> bool:
        return self.completed_at is not None

    def complete(self) -> None:
        self.completed_at = datetime.now(UTC)