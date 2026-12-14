from fastapi import FastAPI
from .routers import v1


api = FastAPI()

api.include_router(v1.router, prefix="/v1", tags=["v1"])


@api.get("/health")
def health(request):
    return 200, {"message": "OK"}