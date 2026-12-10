
from app.models.moderation import (
    ModerationPolicy,
    ModerationResult,
)


class ModerationService:

    def __init__(self, policy: ModerationPolicy | None = None):
        self.policy = policy or ModerationPolicy()

    def update_policy(self, policy: ModerationPolicy):
        self.policy = policy

    def analyze(
        self,
        content: str,
        policy: ModerationPolicy | None = None,
    ) -> ModerationResult:

        # Use the supplied tenant policy, or fall back to the default.
        active_policy = policy or self.policy

        normalized_content = content.lower()

        categories = []
        reasons = []
        risk_score = 0.0

        spam_keywords = [
            "buy now",
            "free money",
            "click here",
            "make money fast",
            "crypto giveaway",
        ]

        abusive_keywords = [
            "you are an idiot",
            "you are stupid",
            "shut up",
            "i will kill you",
        ]

        if "spam" in active_policy.enabled_categories:
            for keyword in spam_keywords:
                if keyword in normalized_content:
                    categories.append("spam")
                    reasons.append(
                        f"Spam indicator detected: {keyword}"
                    )
                    risk_score = max(risk_score, 0.85)

        if "abuse" in active_policy.enabled_categories:
            for keyword in abusive_keywords:
                if keyword in normalized_content:
                    categories.append("abuse")
                    reasons.append(
                        f"Abusive language detected: {keyword}"
                    )
                    risk_score = max(risk_score, 0.95)

        if risk_score >= active_policy.reject_threshold:
            decision = "rejected"

        elif risk_score >= active_policy.flag_threshold:
            decision = "flagged"

        else:
            decision = "approved"

        return ModerationResult(
            decision=decision,
            risk_score=risk_score,
            categories=list(set(categories)),
            reasons=reasons,
        )


moderation_service = ModerationService()
