from fastapi import APIRouter

from . import task


router = APIRouter()
router.include_router(task.router, prefix="/tasks")