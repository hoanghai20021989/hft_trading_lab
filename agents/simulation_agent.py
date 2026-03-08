"""
Simulation agent: writes simulation and backtesting code.
"""
from .base_agent import BaseAgent


class SimulationAgent(BaseAgent):
    """Generates simulation and backtesting Python code for signal evaluation."""

    def __init__(self, model: str, temperature: float = 0.2, max_tokens: int = 8192):
        super().__init__(
            system_prompt_path="prompts/system/simulation.md",
            model=model,
            temperature=temperature,
            max_tokens=max_tokens,
        )
