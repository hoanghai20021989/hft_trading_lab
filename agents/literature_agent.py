"""
Literature agent: maps signals to known academic and industry work.
"""
from .base_agent import BaseAgent


class LiteratureAgent(BaseAgent):
    """Maps signal components to existing literature and identifies novelty."""

    def __init__(self, model: str, temperature: float = 0.3, max_tokens: int = 8192):
        super().__init__(
            system_prompt_path="prompts/system/literature.md",
            model=model,
            temperature=temperature,
            max_tokens=max_tokens,
        )
