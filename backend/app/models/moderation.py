
from typing import Literal

from pydantic import BaseModel, Field


class ModerationResult(BaseModel):
    decision: Literal["approved", "flagged", "rejected"]

    risk_score: float = Field(
        ge=0.0,
        le=1.0,
        description="Risk score between 0 and 1"
    )

    categories: list[str] = Field(default_factory=list)

    reasons: list[str] = Field(default_factory=list)
