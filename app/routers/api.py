from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.settings import settings
from app.core.version import __version__
from app.routers import v1
from app.errors.app import AppError


api = FastAPI(
    debug=settings.debug,
    version=__version__
)

api.include_router(v1.router, prefix="/v1", tags=["v1"])


@api.exception_handler(AppError)
async def app_error_handler(request: Request, exc: AppError):
    return exc.to_response()


@api.get("/health/")
async def health():
    return "OK"