# Problemas comuns

Rode os comandos abaixo na raiz do repositório, onde ficam `main.py`, `pyproject.toml` e `alembic.ini`.

| Sintoma | O que conferir |
| --- | --- |
| `uv: command not found` | Instale o [uv](https://docs.astral.sh/uv/getting-started/installation/) e abra um novo terminal. Confirme com `uv --version`. |
| O Python selecionado é incompatível | Rode `uv python install 3.14`, depois `uv sync --locked --python 3.14`. Confirme com `uv run python --version`. |
| O Uvicorn mostra `Address already in use` | Use outra porta com `uv run uvicorn main:api --reload --port 8001` e abra `http://127.0.0.1:8001/docs`. |
| O Uvicorn não encontra o módulo `main` | Confira o diretório atual e rode `uv run uvicorn main:api --reload`. |
| A rota nova retorna HTTP 404 | Confirme que o módulo foi incluído em `app/routers/v1/__init__.py` e procure a rota completa, com `/v1`, em `/docs`. A branch `main` tem `/health/` pronta; as rotas de tarefas entram pelo [tutorial](primeira-feature.md). |
| A rota retorna HTTP 422 | Confira os campos obrigatórios, os tipos e os limites exibidos em `/docs`. No exemplo de tarefas, envie um `name` entre 1 e 256 caracteres. |
| O banco informa que a tabela não existe | Confira a `DATABASE_URL` usada pelo Uvicorn e pelo Alembic. Rode `uv run alembic upgrade head` e confirme a revisão com `uv run alembic current`. |
| A migration automática veio vazia ou propõe remover uma tabela | Confira se o modelo herda de `Base`, está exportado em `app/models/__init__.py` e aparece em `__all__`. Compare a revisão gerada com a alteração pretendida antes de aplicá-la. |
| O PostgreSQL recusa conexão ou autenticação | Confirme se o servidor está em execução e revise host, porta, banco, usuário e senha na `DATABASE_URL`. O [guia do banco](banco-de-dados.md#postgresql) mostra o formato esperado. |
