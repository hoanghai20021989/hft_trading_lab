"""
Statistics agent: designs statistical tests and evaluates signal quality.
"""
from .base_agent import BaseAgent


class StatisticsAgent(BaseAgent):
    """Evaluates signal statistical quality and guards against overfitting."""

    def __init__(self, model: str, temperature: float = 0.2, max_tokens: int = 8192):
        super().__init__(
            system_prompt_path="prompts/system/statistics.md",
            model=model,
            temperature=temperature,
            max_tokens=max_tokens,
        )
