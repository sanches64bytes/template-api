# template-api

Template para começar uma API com FastAPI, SQLAlchemy assíncrono e Alembic. O ambiente local usa SQLite por padrão e também aceita PostgreSQL.

## Rodar localmente

Você precisa de Git, Python 3.14 e [uv](https://docs.astral.sh/uv/getting-started/installation/). Depois de clonar, execute os comandos na raiz do repositório.

```bash
uv sync --locked
cp .env.example .env
uv run alembic upgrade head
uv run uvicorn main:api --reload
```

No PowerShell, use `Copy-Item .env.example .env` no lugar de `cp`. Se você já configurou um `.env` local, mantenha-o.

- [Swagger UI](http://127.0.0.1:8000/docs) para explorar e chamar a API.
- [Endpoint de saúde](http://127.0.0.1:8000/health/) para confirmar que a API responde com HTTP 200 e o JSON `"OK"`.

O arquivo `database.db` é criado pela migration. O diretório `.venv`, o banco local e o `.env` são ignorados pelo Git.

## Desenvolver no template

| Quero… | Onde começar |
| --- | --- |
| Criar minha primeira rota e gravar dados | [Primeira feature](docs/primeira-feature.md) |
| Configurar o banco ou alterar uma tabela | [Banco de dados e migrations](docs/banco-de-dados.md) |
| Corrigir um erro ao instalar, rodar ou testar | [Problemas comuns](docs/problemas-comuns.md) |

A aplicação FastAPI está em `app/routers/api.py`. O router de `app/routers/v1/` agrupa as rotas sob `/v1`. Os schemas Pydantic ficam em `app/schemas/`, os modelos SQLAlchemy em `app/models/` e o acesso ao banco em `app/repositories/`. Use `app/services/` quando precisar organizar regras de negócio que vão além de uma operação simples.

Para consultar uma implementação mais completa, veja a [branch de exemplo de tarefas](../../tree/example-task-1).
