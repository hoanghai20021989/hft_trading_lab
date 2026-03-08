"""
Writeup agent: produces internal classified research notes.
"""
from .base_agent import BaseAgent


class WriteupAgent(BaseAgent):
    """Produces terse, classified internal research notes."""

    def __init__(self, model: str, temperature: float = 0.4, max_tokens: int = 8192):
        super().__init__(
            system_prompt_path="prompts/system/writeup.md",
            model=model,
            temperature=temperature,
            max_tokens=max_tokens,
        )
