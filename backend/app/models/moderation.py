from typing import Literal

from pydantic import BaseModel, Field, model_validator


class ModerationResult(BaseModel):
    decision: Literal["approved", "flagged", "rejected"]

    risk_score: float = Field(
        ge=0.0,
        le=1.0,
        description="Risk score between 0 and 1"
    )

    categories: list[str] = Field(default_factory=list)

    reasons: list[str] = Field(default_factory=list)


class ModerationPolicy(BaseModel):
    flag_threshold: float = Field(
        default=0.70,
        ge=0.0,
        le=1.0
    )

    reject_threshold: float = Field(
        default=0.90,
        ge=0.0,
        le=1.0
    )

    enabled_categories: list[
        Literal["spam", "abuse"]
    ] = Field(
        default_factory=lambda: ["spam", "abuse"]
    )

    @model_validator(mode="after")
    def validate_thresholds(self):
        if self.reject_threshold <= self.flag_threshold:
            raise ValueError(
                "Reject threshold must be greater than flag threshold"
            )

        return self