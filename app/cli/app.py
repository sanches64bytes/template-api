import typer
import subprocess

from typing import Annotated

from app.core.i18n import gettext as _
from app.core.version import __version__


app = typer.Typer()


@app.command("version")
def version():
    """Exibe a versão atual do projeto no terminal."""
    typer.echo(__version__)


@app.command("dev")
def run(
    host: Annotated[
        str, typer.Argument(help=_("Endereço de escuta da API."))
    ] = "127.0.0.1",
    port: Annotated[int, typer.Argument(help=_("Porta de escuta da API."))] = 8080,
):
    """Inicia o servidor da API em modo de desenvolvimento."""
    subprocess.run(
        [
            "uv",
            "run",
            "uvicorn",
            "main:api",
            "--host",
            host,
            "--port",
            str(port),
            "--reload",
        ],
        env={"ENV_FILE": ".env.dev"},
    )
