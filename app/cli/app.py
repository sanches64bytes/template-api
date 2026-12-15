import subprocess
import sys
from typing import Annotated

import typer

from app.core.i18n import gettext as _
from app.core.version import __version__

app = typer.Typer()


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
    result = subprocess.run(
        [
            sys.executable,
            "-muvicorn",
            "main:api",
            "--host",
            host,
            "--port",
            str(port),
            "--reload",
        ],
        env={"ENV_FILE": ".env.dev"},
    )
    raise typer.Exit(code=result.returncode)


@app.command("check")
def check():
    """Analisa, corrige e formata o código do projeto conforme os padrões configurados."""
    commands = [
        [sys.executable, "-m", "ruff", "check", ".", "--fix"],
        [
            sys.executable,
            "-m",
            "ruff",
            "format",
            ".",
        ],
    ]
    for command in commands:
        result = subprocess.run(command)
    raise typer.Exit(code=result.returncode)


@app.command("test")
def test():
    """Executa a suíte de testes automatizados do projeto."""
    result = subprocess.run(["uv", "run", "pytest"])
    raise typer.Exit(code=result.returncode)
