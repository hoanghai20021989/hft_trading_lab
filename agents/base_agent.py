"""
Base agent for HFT Research Lab.
All agents inherit from this class.
"""
import asyncio
import json
import logging
import re
import time
from abc import ABC
from pathlib import Path
from typing import Any

import anthropic
from pydantic import BaseModel

logger = logging.getLogger(__name__)


class AgentResponse(BaseModel):
    content: str
    classification: str = "public"
    metadata: dict[str, Any] = {}
    tokens_used: int = 0
    model: str = ""


class BaseAgent(ABC):
    """Abstract base agent with retry, rate limiting, and classification enforcement."""

    MAX_RETRIES = 3
    BASE_DELAY = 1.0  # seconds
    CLASSIFICATION_LEVELS = ["public", "internal", "restricted"]
    CLASSIFICATION_PATTERN = r"\[CLASSIFICATION:\s*(public|internal|restricted)\]"

    def __init__(
        self,
        system_prompt_path: str,
        model: str,
        temperature: float = 0.3,
        max_tokens: int = 8192,
        max_requests_per_minute: int = 50,
    ):
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.system_prompt = Path(system_prompt_path).read_text()
        self._client = anthropic.AsyncAnthropic()
        self._semaphore = asyncio.Semaphore(max_requests_per_minute)
        self._request_times: list[float] = []

    async def run(self, input_data: str, context: str = "") -> AgentResponse:
        """Run the agent with retry logic.

        Args:
            input_data: The primary input to the agent.
            context: Optional additional context prepended to the user message.

        Returns:
            AgentResponse with content, classification, and token usage.

        Raises:
            RuntimeError: If all retries are exhausted.
        """
        user_message = input_data
        if context:
            user_message = f"Context:\n{context}\n\n---\n\n{input_data}"

        for attempt in range(self.MAX_RETRIES):
            try:
                await self._rate_limit()
                response = await self._client.messages.create(
                    model=self.model,
                    max_tokens=self.max_tokens,
                    temperature=self.temperature,
                    system=self.system_prompt,
                    messages=[{"role": "user", "content": user_message}],
                )
                content = response.content[0].text
                classification = self._check_classification(content)
                logger.info(
                    json.dumps({
                        "agent": self.__class__.__name__,
                        "model": self.model,
                        "classification": classification,
                        "tokens": response.usage.input_tokens + response.usage.output_tokens,
                    })
                )
                return AgentResponse(
                    content=content,
                    classification=classification,
                    tokens_used=response.usage.input_tokens + response.usage.output_tokens,
                    model=self.model,
                )
            except anthropic.RateLimitError:
                delay = self.BASE_DELAY * (2 ** attempt)
                logger.warning(f"Rate limit hit, retrying in {delay}s (attempt {attempt + 1})")
                await asyncio.sleep(delay)
            except anthropic.APIError as e:
                if attempt == self.MAX_RETRIES - 1:
                    raise
                delay = self.BASE_DELAY * (2 ** attempt)
                logger.warning(f"API error: {e}, retrying in {delay}s")
                await asyncio.sleep(delay)

        raise RuntimeError(
            f"Agent {self.__class__.__name__} failed after {self.MAX_RETRIES} retries"
        )

    async def _rate_limit(self) -> None:
        """Simple token bucket rate limiter using a semaphore and sliding window."""
        async with self._semaphore:
            now = time.monotonic()
            self._request_times = [t for t in self._request_times if now - t < 60]
            self._request_times.append(now)

    def _check_classification(self, content: str) -> str:
        """Extract highest classification level from response content.

        Scans content for [CLASSIFICATION: ...] tags. If none found, applies
        a heuristic keyword check and logs a warning if sensitive content is
        detected without a classification tag.

        Args:
            content: The agent response text to scan.

        Returns:
            The highest classification level found: 'public', 'internal', or 'restricted'.
        """
        tags = re.findall(self.CLASSIFICATION_PATTERN, content, re.IGNORECASE)
        if not tags:
            restricted_keywords = [
                "proprietary",
                "novel weighting",
                "synthetic iceberg",
                "mm inventory",
                "placement_edge",
                "worst_edge",
                "mm_flag weight",
                "execution algo detection",
                "market maker classification",
            ]
            if any(kw in content.lower() for kw in restricted_keywords):
                logger.warning(
                    f"[{self.__class__.__name__}] Response may contain restricted content "
                    "but has no [CLASSIFICATION:] tag"
                )
            return "public"

        level_order = {"restricted": 2, "internal": 1, "public": 0}
        return max(tags, key=lambda x: level_order.get(x.lower(), 0))
