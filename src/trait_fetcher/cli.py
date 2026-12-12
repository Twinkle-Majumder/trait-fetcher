import typer

app = typer.Typer()


@app.command()
def fetch() -> None:
    print("hello")


@app.command()
def stats() -> None:
    print("stats coming soon")


if __name__ == "__main__":
    app()

