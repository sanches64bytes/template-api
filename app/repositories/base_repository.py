from typing import Any, Final

from sqlalchemy.ext.asyncio import AsyncSession

from app.database.base import Base


class EmptyType:
    __slots__ = ()

    def __repr__(self) -> str:
        return "EMPTY"


EMPTY: Final = EmptyType


def extract_empty_items(**kwargs) -> dict[str, Any]:
    return {
        key: value
        for key, value in kwargs.items()
        if value is not EMPTY
    }


class BaseRepository[
    ModelT: Base,
    IdT
]:
    def __init__(
        self,
        session: AsyncSession,
        model: ModelT
    ):
        self.session = session
        self.model = model

    async def create(self, **kwargs) -> ModelT:
        instance = self.model(**kwargs)
        self.session.add(instance)
        await self.session.flush()
        return instance

    async def get(self, id: IdT) -> ModelT | None:
        return await self.session.get(self.model, id)

    async def update(self, id: IdT, **kwargs) -> ModelT | None:
        instance = await self.get(id)
        if instance is None:
            return None
        for key, value in extract_empty_items(**kwargs).items():
            setattr(instance, key, value)
        await self.session.flush()
        return instance

    async def delete(self, id: IdT) -> bool:
        instance = self.get(id)
        if instance is None:
            return False
        await self.session.delete(instance)
        await self.session.flush()
        return True
        