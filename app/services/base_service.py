from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import status

from app.schemas.app import AppErrorSchema


class AppError(Exception):
    status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR
    error_code: str = "internal_server_error"
    message: str = "Ocorreu um erro interno"

    def to_response(self) -> AppErrorSchema:
        return AppErrorSchema(
            code=self.error_code,
            message=self.message
        )


class BaseService:
    def __init__(self, session: AsyncSession):
        self.session = session