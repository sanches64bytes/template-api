from collections.abc import AsyncIterator

import pytest_asyncio
from httpx import AsyncClient, AsyncHTTPTransport
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.database import Base, get_session
from app.routers.api import api


@pytest_asyncio.fixture
async def session() -> AsyncIterator[AsyncSession]:
    """Disponibiliza uma sessão isolada para testes."""

    engine = create_async_engine("sqlite+aiosqlite:///:memory:")

    session_factory = async_sessionmaker(engine, expire_on_commit=False)

    try:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

        async with session_factory as session:
            yield session
    finally:
        await engine.dispose()


@pytest_asyncio.fixture
async def client(session: AsyncSession) -> AsyncIterator[AsyncClient]:
    """Disponibiliza um cliente HTTP para testes da API."""

    async def override_session():
        yield session

    api.dependency_overrides[get_session] = override_session

    try:
        async with AsyncClient(
            transport=AsyncHTTPTransport(app=api), base_url="http://test"
        ) as client:
            yield client
    finally:
        api.dependency_overrides.pop(get_session, None)
