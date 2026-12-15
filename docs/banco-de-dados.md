# Banco de dados e migrations

Execute os comandos na raiz do repositório. A API e o Alembic usam a configuração `DATABASE_URL` de `.env` ou do ambiente do terminal. Se `DATABASE_URL` estiver exportada no terminal, ela tem prioridade sobre o arquivo.

## SQLite

Copie `.env.example` para `.env` na primeira configuração. A URL abaixo usa o arquivo `database.db` na raiz.

```dotenv
DATABASE_URL=sqlite+aiosqlite:///database.db
```

## PostgreSQL

Com um banco e um usuário já criados no PostgreSQL, ajuste o `.env` local. Troque o usuário, a senha, o host, a porta e o nome do banco pelos valores do seu ambiente.

```dotenv
DATABASE_URL=postgresql+asyncpg://usuario:senha@localhost:5432/template_api
```

Se a senha tiver caracteres reservados na URL, aplique codificação percentual. Uma senha com `@`, por exemplo, usa `%40` nessa posição. O usuário precisa ter permissão para aplicar as migrations no schema escolhido.

## Aplicar migrations existentes

```bash
uv run alembic upgrade head
uv run alembic current
```

`upgrade head` aplica as revisões pendentes ao banco configurado. `current` mostra a revisão aplicada. Depois de clonar ou puxar uma mudança que contém migrations, rode `upgrade head` antes de testar as rotas que dependem dessas alterações.

## Criar uma migration

1. Aplique as revisões pendentes e confira se está usando o banco de desenvolvimento.
2. Crie ou ajuste um modelo que herda de `Base`. Para um modelo novo, importe-o em `app/models/__init__.py` e inclua seu nome em `__all__`. O Alembic carrega esses modelos para preencher `Base.metadata`. Para continuar o [tutorial de tarefas](primeira-feature.md), adicione este atributo dentro da classe `Task` em `app/models/task.py`.

   ```python
   priority: Mapped[int | None] = mapped_column()
   ```

   A coluna aceita `NULL`, então as tarefas existentes podem ficar sem prioridade.
3. Gere a revisão e abra o novo arquivo em `migrations/versions/`.

   ```bash
   uv run alembic revision --autogenerate -m "add task priority"
   ```

4. Confira as operações de `upgrade()` e `downgrade()`. No exemplo acima, `upgrade()` deve adicionar `tasks.priority` e `downgrade()` deve remover essa coluna. Se aparecer uma remoção de tabela inesperada, confira os modelos registrados antes de aplicar.
5. Execute `uv run alembic upgrade head`, teste a alteração na API e versione o modelo e a migration juntos.

Na branch `main`, a primeira migration já cria `tasks`. O [tutorial](primeira-feature.md) adiciona o modelo correspondente. Se você estiver usando o template para um domínio diferente, tenha isso em mente ao revisar o resultado do `--autogenerate`, pois uma tabela sem modelo registrado pode aparecer como candidata à remoção.
