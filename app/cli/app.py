import typer


app = typer.Typer()


@app.command()
def version():
    typer.echo("v1.0.0")