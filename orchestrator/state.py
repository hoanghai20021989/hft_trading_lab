"""
Pipeline state management with JSON checkpointing.
"""
import json
from pathlib import Path
from typing import Optional

from pydantic import BaseModel, Field


class PipelineState(BaseModel):
    project_name: str
    current_stage: str = "init"
    completed_stages: list[str] = Field(default_factory=list)
    model_path: Optional[str] = None
    decomposition: Optional[str] = None
    hypotheses: Optional[str] = None
    selected_hypothesis_ids: list[str] = Field(default_factory=list)
    specifications: dict[str, str] = Field(default_factory=dict)
    simulations: dict[str, str] = Field(default_factory=dict)
    statistics: dict[str, str] = Field(default_factory=dict)
    adversarial_reviews: dict[str, str] = Field(default_factory=dict)
    research_notes: dict[str, str] = Field(default_factory=dict)

    def save(self, path: Path) -> None:
        """Serialize state to JSON file.

        Args:
            path: Destination file path. Parent directories are created if needed.
        """
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self.model_dump_json(indent=2))

    @classmethod
    def load(cls, path: Path) -> "PipelineState":
        """Deserialize state from JSON file.

        Args:
            path: Path to the JSON state file.

        Returns:
            A PipelineState instance populated from the file.
        """
        return cls.model_validate_json(path.read_text())

    def mark_stage_complete(self, stage: str) -> None:
        """Mark a pipeline stage as complete and advance current_stage.

        Args:
            stage: The stage identifier to mark complete.
        """
        if stage not in self.completed_stages:
            self.completed_stages.append(stage)
        self.current_stage = stage
