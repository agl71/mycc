import click


@click.group()
def cli():
    """mycc - My CLI tool."""
    pass


@cli.command()
@click.argument("name", default="World")
def hello(name: str):
    """Say hello."""
    click.echo(f"Hello, {name}!")


if __name__ == "__main__":
    cli()
