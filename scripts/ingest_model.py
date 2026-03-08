"""
Ingest a new model into the research lab.
Usage: python scripts/ingest_model.py --model-file vault/models/xfade.md --name xfade
"""
import asyncio
from pathlib import Path

import typer
from orchestrator.pipeline import HFTResearchPipeline

app = typer.Typer()


@app.command()
def ingest(
    model_file: str = typer.Argument(..., help="Path to model description markdown"),
    name: str = typer.Option(..., help="Short name for the model"),
):
    """Ingest a trading model description and run the decomposition agent."""
    vault_path = Path("vault/models") / f"{name}.md"
    vault_path.parent.mkdir(parents=True, exist_ok=True)
    vault_path.write_text(Path(model_file).read_text())

    pipeline = HFTResearchPipeline(project_name=f"ingest_{name}")
    asyncio.run(pipeline.ingest_model(str(vault_path)))
    typer.echo(f"Model '{name}' ingested. Decomposition saved to projects/ingest_{name}/")


if __name__ == "__main__":
    app()
