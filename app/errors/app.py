from fastapi import status
from fastapi.responses import JSONResponse

from app.core.i18n import gettext as _
from app.schemas.app import AppErrorSchema


class AppError(Exception):
    status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR
    error_code: str = "internal_server_error"
    detail: str = _("Ocorreu um erro interno")

    def __init__(
        self,
        *args,
        **kwargs
    ):
        if args:
            self.detail = self.detail % args
        if kwargs:
            self.detail = self.detail % kwargs
        super().__init__(self.detail)

    def to_schema(self) -> AppErrorSchema:
        return AppErrorSchema(
            error_code=self.error_code,
            detail=self.detail
        )
    
    def to_response(self) -> JSONResponse:
        return JSONResponse(
            self.to_schema().model_dump(),
            status_code=self.status_code
        )

    