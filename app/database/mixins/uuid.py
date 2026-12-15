from uuid import UUID, uuid4

from sqlalchemy.orm import Mapped, mapped_column


class UUIDMixin:
    """Define o identificador do registro como UUID para dificultar a enumeração de registros."""

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
