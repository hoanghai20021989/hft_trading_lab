"""
Decomposition agent: breaks trading model descriptions into atomic signal components.
"""
from .base_agent import BaseAgent


class DecompositionAgent(BaseAgent):
    """Decomposes trading models into atomic signal primitives."""

    def __init__(self, model: str, temperature: float = 0.3, max_tokens: int = 8192):
        super().__init__(
            system_prompt_path="prompts/system/decomposition.md",
            model=model,
            temperature=temperature,
            max_tokens=max_tokens,
        )
