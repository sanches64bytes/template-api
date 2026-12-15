from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.base import Base


class BaseRepository[ModelT: Base, IdT]:
    """
    Repositório base genérico que fornece operações CRUD comuns
    aos modelos da aplicação.

    Centraliza a lógica de acesso e manipulação de dados, permitindo
    a reutilização de código e eliminando a necessidade de implementar
    as mesmas operações em cada repositório.

    Type Parameters:
        ModelT: Tipo do modelo SQLAlchemy gerenciado pelo repositório.
        IdT: Tipo do identificador do modelo.
    """

    model: type[ModelT]

    def __init__(self, session: AsyncSession, model: type[ModelT] | None = None):
        self.session = session
        if model is not None:
            self.model = model

    async def create(self, model: ModelT) -> ModelT:
        self.session.add(model)
        await self.session.flush()
        await self.session.refresh(model)
        return model

    async def get(self, id: IdT) -> ModelT | None:
        return await self.session.get(self.model, id)

    async def list(self) -> Sequence[ModelT]:
        statement = select(self.model)
        result = await self.session.scalars(statement)
        return result.all()

    async def update(self, model: ModelT, **fields) -> ModelT | None:
        for name, value in fields.items():
            setattr(model, name, value)
        await self.session.flush()
        await self.session.refresh(model)
        return model

    async def delete(self, model: ModelT):
        await self.session.delete(model)
        await self.session.flush()
