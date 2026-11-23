
import pytest
from pydantic import ValidationError

from app.models.moderation import ModerationPolicy
from app.services.moderation import ModerationService


def test_normal_comment_is_approved():
    service = ModerationService()

    result = service.analyze(
        "I really enjoyed this article!"
    )

    assert result.decision == "approved"
    assert result.risk_score == 0.0


def test_spam_comment_is_flagged():
    service = ModerationService()

    result = service.analyze(
        "Buy now! Free money!"
    )

    assert result.decision == "flagged"
    assert result.risk_score == 0.85
    assert "spam" in result.categories


def test_abusive_comment_is_rejected():
    service = ModerationService()

    result = service.analyze(
        "You are an idiot"
    )

    assert result.decision == "rejected"
    assert result.risk_score == 0.95
    assert "abuse" in result.categories


def test_disabled_spam_category_is_ignored():
    policy = ModerationPolicy(
        enabled_categories=["abuse"]
    )

    service = ModerationService(policy)

    result = service.analyze("Buy now! Free money!")

    assert result.decision == "approved"
    assert result.risk_score == 0.0


def test_custom_thresholds_are_applied():
    policy = ModerationPolicy(
        flag_threshold=0.80,
        reject_threshold=0.90
    )

    service = ModerationService(policy)

    result = service.analyze("Buy now! Free money!")

    assert result.decision == "flagged"


def test_invalid_thresholds_are_rejected():
    with pytest.raises(ValidationError):
        ModerationPolicy(
            flag_threshold=0.95,
            reject_threshold=0.70
        )


def test_invalid_category_is_rejected():
    with pytest.raises(ValidationError):
        ModerationPolicy(
            enabled_categories=["spam", "fake_category"]
        )
