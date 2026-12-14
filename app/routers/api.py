from fastapi import FastAPI
from app.routers import v1


api = FastAPI()

api.include_router(v1.router, prefix="/v1", tags=["v1"])


@api.get("/health")
async def health():
    return "OK"