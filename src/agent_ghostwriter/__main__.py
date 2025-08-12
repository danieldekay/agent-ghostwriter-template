"""Command line interface for Agent Ghostwriter."""

import sys
from typing import Optional

import click
from rich.console import Console
from rich.traceback import install

from . import __version__
from .config import Config
from .core import ContentGenerator

# Install rich traceback handling
install(show_locals=True)

console = Console()


@click.group()
@click.version_option(version=__version__, prog_name="agent-ghostwriter")
@click.option(
    "--config", "-c", type=click.Path(exists=True), help="Path to configuration file"
)
@click.pass_context
def cli(ctx: click.Context, config: Optional[str]) -> None:
    """Agent Ghostwriter - AI-powered content generation toolkit."""
    ctx.ensure_object(dict)

    try:
        ctx.obj["config"] = Config.load(config) if config else Config()
        ctx.obj["generator"] = ContentGenerator(ctx.obj["config"])
    except Exception as e:
        console.print(f"[red]Error initializing application: {e}[/red]")
        sys.exit(1)


@cli.command()
@click.argument("prompt", type=str)
@click.option("--output", "-o", type=click.Path(), help="Output file path")
@click.option("--template", "-t", type=str, help="Template to use")
@click.pass_context
def generate(
    ctx: click.Context, prompt: str, output: Optional[str], template: Optional[str]
) -> None:
    """Generate content based on a prompt."""
    try:
        generator: ContentGenerator = ctx.obj["generator"]

        with console.status("[bold green]Generating content..."):
            result = generator.generate(prompt, template=template)

        if output:
            with open(output, "w", encoding="utf-8") as f:
                f.write(result)
            console.print(f"[green]Content written to {output}[/green]")
        else:
            console.print("\n[bold]Generated Content:[/bold]")
            console.print(result)

    except Exception as e:
        console.print(f"[red]Error generating content: {e}[/red]")
        sys.exit(1)


@cli.command()
@click.pass_context
def info(ctx: click.Context) -> None:
    """Show application information."""
    config: Config = ctx.obj["config"]

    console.print("[bold]Agent Ghostwriter[/bold]")
    console.print(f"Version: {__version__}")
    console.print(f"Config file: {config.config_file or 'Default'}")
    console.print(f"Output format: {config.output_format}")


def main() -> None:
    """Main entry point."""
    cli()


if __name__ == "__main__":
    main()
