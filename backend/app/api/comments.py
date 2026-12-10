
import uuid

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.models import (
    CommentRecord,
    ModerationPolicyRecord,
    ModerationResultRecord,
)
from app.db.session import get_db
from app.models.comment import CommentCreate
from app.models.moderation import ModerationPolicy
from app.services.moderation import moderation_service


router = APIRouter(
    prefix="/comments",
    tags=["Comments"],
)


# Temporary development tenant.
# Authentication will resolve the tenant automatically later.
DEVELOPMENT_TENANT_ID = uuid.UUID(
    "00000000-0000-0000-0000-000000000001"
)


@router.post("/", status_code=status.HTTP_201_CREATED)
async def receive_comment(
    comment: CommentCreate,
    db: Session = Depends(get_db),
):
    try:
        # 1. Retrieve this tenant's saved moderation policy.
        policy_record = db.query(ModerationPolicyRecord).filter_by(
            tenant_id=DEVELOPMENT_TENANT_ID
        ).first()

        # 2. Create and persist a default policy if none exists.
        if policy_record is None:
            default_policy = ModerationPolicy()

            policy_record = ModerationPolicyRecord(
                tenant_id=DEVELOPMENT_TENANT_ID,
                flag_threshold=default_policy.flag_threshold,
                reject_threshold=default_policy.reject_threshold,
                enabled_categories=default_policy.enabled_categories,
            )

            db.add(policy_record)
            db.flush()

        # 3. Convert the database record into a validated policy.
        tenant_policy = ModerationPolicy(
            flag_threshold=policy_record.flag_threshold,
            reject_threshold=policy_record.reject_threshold,
            enabled_categories=policy_record.enabled_categories,
        )

        # 4. Analyze the comment using the tenant's saved policy.
        moderation_result = moderation_service.analyze(
            comment.content,
            policy=tenant_policy,
        )

        # 5. Create the comment database record.
        comment_record = CommentRecord(
            tenant_id=DEVELOPMENT_TENANT_ID,
            content=comment.content,
            author_name=comment.author_name,
            source=comment.source,
            external_id=comment.external_id,
        )

        db.add(comment_record)
        db.flush()

        # 6. Create the moderation result database record.
        moderation_record = ModerationResultRecord(
            comment_id=comment_record.id,
            decision=moderation_result.decision,
            risk_score=moderation_result.risk_score,
            categories=moderation_result.categories,
            reasons=moderation_result.reasons,
        )

        db.add(moderation_record)

        # 7. Save the policy (if newly created), comment,
        #    and moderation result in one transaction.
        db.commit()
        db.refresh(comment_record)

    except Exception:
        db.rollback()
        raise

    return {
        "status": "processed",
        "message": "Comment successfully analyzed and saved by ModerateIQ",
        "data": {
            "comment": {
                "id": str(comment_record.id),
                "content": comment_record.content,
                "author_name": comment_record.author_name,
                "source": comment_record.source,
                "external_id": comment_record.external_id,
                "created_at": comment_record.created_at.isoformat(),
            },
            "moderation": moderation_result.model_dump(),
        },
    }
