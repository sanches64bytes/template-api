from fastapi import APIRouter
from . import (tasks, )


router = APIRouter()
router.include_router("/tasks", tasks.router)


@router.get("/hello")
def hello():
    return "Olá, mundo!"