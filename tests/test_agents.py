"""
Tests for agent infrastructure.
"""
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from agents.base_agent import AgentResponse, BaseAgent
from orchestrator.classification import ClassificationEnforcer, ClassificationError


class ConcreteAgent(BaseAgent):
    """Concrete agent for testing (BaseAgent is abstract but has no abstract methods)."""
    pass


@pytest.fixture
def agent(tmp_path):
    prompt_file = tmp_path / "prompt.md"
    prompt_file.write_text("You are a test agent.")
    return ConcreteAgent(
        system_prompt_path=str(prompt_file),
        model="claude-sonnet-4-20250514",
        temperature=0.3,
    )


def test_check_classification_public(agent):
    assert agent._check_classification("This is a public document.") == "public"


def test_check_classification_tagged(agent):
    content = "Signal details [CLASSIFICATION: restricted]"
    assert agent._check_classification(content) == "restricted"


def test_check_classification_multiple_tags(agent):
    content = "[CLASSIFICATION: public] ... [CLASSIFICATION: restricted] ..."
    assert agent._check_classification(content) == "restricted"


def test_check_classification_internal_tag(agent):
    content = "Internal process [CLASSIFICATION: internal]"
    assert agent._check_classification(content) == "internal"


def test_check_classification_highest_wins(agent):
    content = "[CLASSIFICATION: internal] ... [CLASSIFICATION: public] ..."
    assert agent._check_classification(content) == "internal"


def test_enforcer_passes_clean_content():
    enforcer = ClassificationEnforcer(audit_log_path="/tmp/test_audit.log")
    content = "[CLASSIFICATION: public] This is public."
    result = enforcer.enforce(content)
    assert result == content


def test_enforcer_passes_tagged_restricted():
    enforcer = ClassificationEnforcer(audit_log_path="/tmp/test_audit.log")
    content = "[CLASSIFICATION: restricted] This describes a synthetic iceberg detection method."
    result = enforcer.enforce(content, strict=True)
    assert result == content


def test_enforcer_raises_on_untagged_restricted():
    enforcer = ClassificationEnforcer(audit_log_path="/tmp/test_audit.log")
    content = "This describes a synthetic iceberg detection method."
    with pytest.raises(ClassificationError):
        enforcer.enforce(content, strict=True)


def test_enforcer_warns_not_raises_in_non_strict():
    enforcer = ClassificationEnforcer(audit_log_path="/tmp/test_audit.log")
    content = "This describes a synthetic iceberg detection method."
    # Should not raise in non-strict mode
    result = enforcer.enforce(content, strict=False)
    assert result == content


def test_enforcer_tag_document():
    enforcer = ClassificationEnforcer(audit_log_path="/tmp/test_audit.log")
    result = enforcer.tag_document("content", "restricted")
    assert "RESTRICTED" in result
    assert "content" in result


def test_enforcer_tag_document_internal():
    enforcer = ClassificationEnforcer(audit_log_path="/tmp/test_audit.log")
    result = enforcer.tag_document("body text", "internal")
    assert "INTERNAL" in result
    assert "body text" in result


def test_enforcer_tag_document_public():
    enforcer = ClassificationEnforcer(audit_log_path="/tmp/test_audit.log")
    result = enforcer.tag_document("open data", "public")
    assert "PUBLIC" in result
    assert "open data" in result


def test_enforcer_audit_log_writes(tmp_path):
    log_path = tmp_path / "audit.log"
    enforcer = ClassificationEnforcer(audit_log_path=str(log_path))
    enforcer.audit_log("test_agent", "restricted", "some content")
    assert log_path.exists()
    log_text = log_path.read_text()
    assert "test_agent" in log_text
    assert "restricted" in log_text


def test_agent_response_defaults():
    resp = AgentResponse(content="hello")
    assert resp.classification == "public"
    assert resp.tokens_used == 0
    assert resp.metadata == {}
