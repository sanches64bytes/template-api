"""Exemplifica como integrar uma rota a um serviço. Pode ser removido ao adaptar o projeto."""

from fastapi import APIRouter


router = APIRouter(tags=["tasks"])
