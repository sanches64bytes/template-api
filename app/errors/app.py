from fastapi import status
from fastapi.responses import JSONResponse

from app.schemas.app import AppErrorSchema


class AppError(Exception):
    status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR
    error_code: str = "internal_server_error"
    message: str = "Ocorreu um erro interno"

    def __init__(
        self,
        *args,
        **kwargs
    ):
        if args:
            self.message = self.message % args
        if kwargs:
            self.message = self.message % kwargs
        super().__init__(self.message)

    def to_schema(self) -> AppErrorSchema:
        return AppErrorSchema(
            code=self.error_code,
            message=self.message
        )
    
    def to_response(self) -> JSONResponse:
        return JSONResponse(
            self.to_schema().model_dump(),
            status_code=self.status_code
        )

    