from sqlalchemy.ext.asyncio import create_async_engine

from config.settings import settings


engine = create_async_engine(
    settings.database_url,
    pool_pre_ping=True
)