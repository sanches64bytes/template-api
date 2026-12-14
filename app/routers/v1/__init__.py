from fastapi import APIRouter
from . import (tasks, )


router = APIRouter()

# Inclui as rotas de exemplo. Remova esta linha se não precisar delas.
router.include_router(tasks.router, prefix="/tasks")