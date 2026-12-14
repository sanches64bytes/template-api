from fastapi import FastAPI
from app.core.settings import settings
from app.core.version import __version__
from app.routers import v1


api = FastAPI(
    debug=settings.debug,
    version=__version__
)

api.include_router(v1.router, prefix="/v1", tags=["v1"])


@api.get("/health/")
async def health():
    return "OK"