"""
Adversarial agent: red-teams signals for failure modes and competitive risks.
"""
from .base_agent import BaseAgent


class AdversarialAgent(BaseAgent):
    """Red-teams proposed signals as both internal skeptic and external competitor."""

    def __init__(self, model: str, temperature: float = 0.5, max_tokens: int = 8192):
        super().__init__(
            system_prompt_path="prompts/system/adversarial.md",
            model=model,
            temperature=temperature,
            max_tokens=max_tokens,
        )
