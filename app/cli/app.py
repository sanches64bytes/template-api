import typer


app = typer.Typer()


@app.command("version")
def version():
    """Exibe a versão atual do projeto no terminal."""
    typer.echo("v1.0.0")


@app.command("hello")
def hello():
    typer.echo("Olá, mundo!")