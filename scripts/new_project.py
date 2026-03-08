"""
Initialize a new research project.
Usage: python scripts/new_project.py --name my_project --hypothesis-id H001
"""
from pathlib import Path

import typer
from rich.console import Console

console = Console()
app = typer.Typer()


@app.command()
def new_project(
    name: str = typer.Argument(..., help="Project name"),
    hypothesis_id: str = typer.Option("", help="Hypothesis ID to start from"),
):
    """Initialize a new research project directory structure."""
    project_dir = Path("projects") / name
    for sub in ["code", "results", "notes", "reviews"]:
        (project_dir / sub).mkdir(parents=True, exist_ok=True)

    if hypothesis_id:
        (project_dir / "hypothesis.md").write_text(
            f"# Hypothesis: {hypothesis_id}\n\n<!-- Fill in the research question -->\n"
        )
    console.print(f"[green]Project '{name}' initialized at {project_dir}[/green]")


if __name__ == "__main__":
    app()
