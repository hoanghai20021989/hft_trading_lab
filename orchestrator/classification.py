"""
Classification enforcement for HFT Research Lab outputs.
All agent outputs must carry explicit classification tags.
"""
import hashlib
import logging
import re
from datetime import datetime
from pathlib import Path

logger = logging.getLogger(__name__)


class ClassificationError(Exception):
    pass


CLASSIFICATION_PATTERN = re.compile(
    r"\[CLASSIFICATION:\s*(public|internal|restricted)\]", re.IGNORECASE
)

RESTRICTED_KEYWORDS = [
    "weighted imbalance",
    "synthetic iceberg",
    "mm inventory",
    "execution algo detection",
    "market maker classification",
    "placement_edge",
    "worst_edge",
    "mm_flag weight",
]


class ClassificationEnforcer:
    """Enforces classification tagging on all pipeline outputs."""

    BANNERS = {
        "public": "<!-- CLASSIFICATION: PUBLIC — Safe for external sharing -->",
        "internal": "<!-- CLASSIFICATION: INTERNAL — NDA required -->",
        "restricted": "<!-- CLASSIFICATION: RESTRICTED — Proprietary IP. No interns. No JIRA. -->",
    }

    def __init__(self, audit_log_path: str = "logs/classification_audit.log"):
        self.audit_log_path = Path(audit_log_path)
        self.audit_log_path.parent.mkdir(parents=True, exist_ok=True)

    def enforce(self, content: str, strict: bool = True) -> str:
        """Validate classification tags in content.

        Args:
            content: The document or agent output to validate.
            strict: If True, raise ClassificationError when restricted keywords
                    are found without a [CLASSIFICATION:] tag. If False, only warn.

        Returns:
            The original content if validation passes.

        Raises:
            ClassificationError: If strict=True and untagged restricted content is detected.
        """
        tags = CLASSIFICATION_PATTERN.findall(content)
        if not tags:
            hits = [kw for kw in RESTRICTED_KEYWORDS if kw.lower() in content.lower()]
            if hits and strict:
                raise ClassificationError(
                    f"Content appears restricted (keywords: {hits}) but has no [CLASSIFICATION:] tag. "
                    "Add [CLASSIFICATION: restricted] to the output."
                )
            if hits:
                logger.warning(f"Untagged potentially restricted content. Keywords: {hits}")
        return content

    def audit_log(self, agent_name: str, classification: str, content: str) -> None:
        """Append an audit entry to the classification audit log.

        Args:
            agent_name: Name of the agent that produced the content.
            classification: Classification level assigned.
            content: The content being logged (hashed for storage).
        """
        content_hash = hashlib.sha256(content.encode()).hexdigest()[:12]
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "agent": agent_name,
            "classification": classification,
            "content_hash": content_hash,
        }
        with self.audit_log_path.open("a") as f:
            f.write(str(entry) + "\n")

    def tag_document(self, content: str, classification: str) -> str:
        """Prepend a classification banner to a document.

        Args:
            content: Document content to tag.
            classification: Classification level (public/internal/restricted).

        Returns:
            Document with classification banner prepended.
        """
        banner = self.BANNERS.get(classification.lower(), self.BANNERS["public"])
        return f"{banner}\n\n{content}"
