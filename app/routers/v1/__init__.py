from fastapi import APIRouter
from . import (tasks, )


router = APIRouter()
router.include_router(tasks.router, prefix="/tasks")


@router.get("/hello/")
def hello():
    return "Olá, mundo!"