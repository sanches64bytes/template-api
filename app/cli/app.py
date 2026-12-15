import subprocess
import sys
from typing import Annotated

import typer

from app.core.i18n import gettext as _
from app.core.version import __version__

app = typer.Typer()


def run_module(module, *args, env: subprocess._ENV | None = None):
    args = map(str, args)
    result = subprocess.run([sys.executable, "-m", module, *args], env=env)
    if result.returncode != 0:
        raise typer.Exit(code=result.returncode)


@app.command("version")
def version():
    """Exibe a versão atual do projeto no terminal."""
    typer.echo(__version__)


@app.command("dev")
def run(
    host: Annotated[str, typer.Argument(help=_("Endereço de escuta da API."))] = "127.0.0.1",
    port: Annotated[int, typer.Argument(help=_("Porta de escuta da API."))] = 8080,
):
    """Inicia o servidor da API em modo de desenvolvimento."""
    run_module(
        "uvicorn",
        "main:api",
        "--host",
        host,
        "--port",
        port,
        "--reload",
        env={"ENV_FILE": ".env.dev"},
    )


@app.command("check")
def check():
    """Analisa, corrige e formata o código do projeto conforme os padrões configurados."""
    run_module("ruff", "check", ".", "--fix")
    run_module("ruff", "format", ".")


@app.command("test")
def test():
    """Executa a suíte de testes automatizados do projeto."""
    run_module("pytest")


@app.command("makemigrations")
def makemigrations(message: Annotated[str, typer.Option("--message", "-m")]):
    """Gera automaticamente uma migração com base nas alterações dos modelos."""
    run_module("alembic", "revision", "--autogenerate", "-m", f'"{message}"')


@app.command("migrate")
def migrate():
    """Aplica as migrações pendentes ao banco de dados e exibe a revisão atual."""
    run_module("alembic", "upgrade", "head")
    run_module("alembic", "current")
