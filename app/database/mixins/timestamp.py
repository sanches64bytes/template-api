from datetime import datetime

from sqlalchemy import DateTime, func
from sqlalchemy.orm import MappedColumn, mapped_column


class TimestampMixin:
    """Adiciona campos que registram quando o registro foi criado e atualizado pela última vez."""

    created_at: MappedColumn[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at: MappedColumn[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )