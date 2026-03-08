"""
Specification agent: produces formal, implementable signal specifications.
"""
from .base_agent import BaseAgent


class SpecificationAgent(BaseAgent):
    """Turns research hypotheses into formal signal specifications."""

    def __init__(self, model: str, temperature: float = 0.2, max_tokens: int = 8192):
        super().__init__(
            system_prompt_path="prompts/system/specification.md",
            model=model,
            temperature=temperature,
            max_tokens=max_tokens,
        )
