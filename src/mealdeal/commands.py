import click

@click.group()
def main() -> None:
    """Main Function for the MealDeal CLI."""

@main.command()
def add() -> None:
    """Add a recipe to the database."""

    click.echo("Adding a recipe...")

@main.command()
def remove() -> None:
    """Remove a recipe from the database."""

    click.echo("Removing a recipe...")

@main.command()
def show() -> None:
    """Show a recipe/recipes from the database."""

    click.echo("Showing a recipe...")