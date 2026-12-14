import typer

from app.core.version import __version__

app = typer.Typer()


@app.command("version")
def version():
    """Exibe a versão atual do projeto no terminal."""
    typer.echo(__version__)


@app.command("hello")
def hello():
    typer.echo("Olá, mundo!")