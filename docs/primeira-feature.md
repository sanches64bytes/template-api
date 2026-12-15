# Primeira feature

Parta da branch `main` com a [API rodando no ambiente local](../README.md#rodar-localmente). Você vai registrar uma rota em `/v1`, depois criar e consultar uma tarefa pelo Swagger.

## 1. Registrar uma rota

Crie `app/routers/v1/tasks.py` com um endpoint simples.

```python
from fastapi import APIRouter

router = APIRouter(prefix="/tasks")


@router.get("/ping/")
async def ping():
    return {"resource": "tasks"}
```

Atualize `app/routers/v1/__init__.py` para incluir o router de tarefas.

```python
from fastapi import APIRouter

from . import tasks

router = APIRouter()
router.include_router(tasks.router, tags=["tasks"])
```

Abra [`GET /v1/tasks/ping/`](http://127.0.0.1:8000/v1/tasks/ping/) e confira se o retorno é `{"resource":"tasks"}`. O prefixo `/v1` vem do router principal e `/tasks` vem do módulo novo.

## 2. Mapear a tabela e criar os schemas

A migration inicial do template já cria a tabela `tasks`. Crie `app/models/task.py` para mapear essa tabela.

```python
from datetime import datetime

from sqlalchemy import DateTime, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base
from app.database.mixins import TimestampMixin, UUIDMixin


class Task(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "tasks"

    name: Mapped[str] = mapped_column(String(256))
    description: Mapped[str | None] = mapped_column(Text)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
```

Exporte `Task` em `app/models/__init__.py` para que o Alembic importe o modelo ao comparar o schema.

```python
from .task import Task

__all__ = ("Task",)
```

Crie `app/schemas/tasks.py` para validar a entrada e definir os campos da resposta.

```python
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class TaskCreate(BaseModel):
    name: str = Field(min_length=1, max_length=256)
    description: str | None = None


class TaskRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    description: str | None
```

## 3. Persistir e consultar a tarefa

Crie `app/repositories/task_repository.py` usando o repositório base do template.

```python
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.task import Task
from app.repositories.base_repository import BaseRepository


class TaskRepository(BaseRepository[Task, UUID]):
    def __init__(self, session: AsyncSession):
        super().__init__(session, Task)
```

Substitua o conteúdo de `app/routers/v1/tasks.py` pelo exemplo abaixo. `DatabaseSession` fornece uma sessão por requisição e o `commit()` confirma a criação.

```python
from uuid import UUID

from fastapi import APIRouter, HTTPException, status

from app.dependencies.database import DatabaseSession
from app.models.task import Task
from app.repositories.task_repository import TaskRepository
from app.schemas.tasks import TaskCreate, TaskRead

router = APIRouter(prefix="/tasks")


@router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
async def create_task(payload: TaskCreate, session: DatabaseSession):
    task = await TaskRepository(session).create(Task(**payload.model_dump()))
    await session.commit()
    return task


@router.get("/{task_id}/", response_model=TaskRead)
async def get_task(task_id: UUID, session: DatabaseSession):
    task = await TaskRepository(session).get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return task
```

No [Swagger UI](http://127.0.0.1:8000/docs), execute `POST /v1/tasks/` com o seguinte JSON.

```json
{"name": "Minha primeira tarefa"}
```

O retorno esperado é HTTP 201, com o nome, um UUID e `description` igual a `null`. Copie o UUID e consulte `GET /v1/tasks/{task_id}/` para conferir que a tarefa foi gravada. Envie um nome vazio no `POST` para observar a validação com HTTP 422.

Quando adicionar uma regra como impedir que a mesma tarefa seja concluída duas vezes, coloque-a em `app/services/`. A [branch de exemplo de tarefas](../../../tree/example-task-1) mostra essa divisão. Para acrescentar uma coluna à tabela, siga o [guia de migrations](banco-de-dados.md#criar-uma-migration).
