"""
Hypothesis agent: generates ranked research hypotheses from decomposed model signals.
"""
from .base_agent import BaseAgent


class HypothesisAgent(BaseAgent):
    """Generates novel research hypotheses from signal decomposition."""

    def __init__(self, model: str, temperature: float = 0.7, max_tokens: int = 8192):
        super().__init__(
            system_prompt_path="prompts/system/hypothesis.md",
            model=model,
            temperature=temperature,
            max_tokens=max_tokens,
        )
