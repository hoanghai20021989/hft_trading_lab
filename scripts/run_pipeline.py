"""
Run the full research pipeline.
Usage: python scripts/run_pipeline.py --model-file vault/models/xfade.md --project xfade_v1
"""
import asyncio
from pathlib import Path

import typer
from orchestrator.pipeline import HFTResearchPipeline

app = typer.Typer()


@app.command()
def run(
    model_file: str = typer.Argument(..., help="Path to model description"),
    project: str = typer.Option(..., help="Project name"),
    config: str = typer.Option("config/settings.yaml", help="Path to settings.yaml"),
):
    """Run the full HFT signal research pipeline end-to-end."""
    pipeline = HFTResearchPipeline(project_name=project, config_path=config)
    asyncio.run(pipeline.run_full(model_file))


if __name__ == "__main__":
    app()
