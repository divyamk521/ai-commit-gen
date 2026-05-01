import click
from rich.console import Console
from aicommit.core.logger import logger
from aicommit.core.config import settings

console = Console()


@click.command()
@click.option("--debug", is_flag=True, help="Enable debug mode")
def main(debug: bool):
    """
    AI-powered Git Commit Message Generator
    """

    try:
        if debug:
            logger.setLevel("DEBUG")

        console.print("[bold cyan]🚀 AI Commit Generator Initialized[/bold cyan]")

        # Validate config early (backend practice)
        settings.validate()

        logger.info("Application started successfully")

    except Exception as e:
        console.print(f"[bold red]Error:[/bold red] {e}")
        logger.error(str(e))