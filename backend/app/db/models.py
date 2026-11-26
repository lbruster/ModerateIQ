
import uuid

from datetime import datetime

from sqlalchemy import (
    DateTime,
    Float,
    ForeignKey,
    JSON,
    String,
    Text,
    UniqueConstraint,
    Uuid,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class Tenant(Base):
    __tablename__ = "tenants"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4
    )

    name: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )


class CommentRecord(Base):
    __tablename__ = "comments"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4
    )

    tenant_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey("tenants.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    content: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    author_name: Mapped[str | None] = mapped_column(
        String(200),
        nullable=True
    )

    source: Mapped[str] = mapped_column(
        String(100),
        default="api",
        nullable=False
    )

    external_id: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )


class ModerationResultRecord(Base):
    __tablename__ = "moderation_results"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4
    )

    comment_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey("comments.id", ondelete="CASCADE"),
        nullable=False,
        unique=True
    )

    decision: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    risk_score: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    categories: Mapped[list] = mapped_column(
        JSON,
        default=list,
        nullable=False
    )

    reasons: Mapped[list] = mapped_column(
        JSON,
        default=list,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )


class ModerationPolicyRecord(Base):
    __tablename__ = "moderation_policies"

    __table_args__ = (
        UniqueConstraint(
            "tenant_id",
            name="uq_moderation_policy_tenant"
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4
    )

    tenant_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey("tenants.id", ondelete="CASCADE"),
        nullable=False
    )

    flag_threshold: Mapped[float] = mapped_column(
        Float,
        default=0.70,
        nullable=False
    )

    reject_threshold: Mapped[float] = mapped_column(
        Float,
        default=0.90,
        nullable=False
    )

    enabled_categories: Mapped[list] = mapped_column(
        JSON,
        default=lambda: ["spam", "abuse"],
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
