
import uuid

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.models import ModerationPolicyRecord
from app.db.session import get_db
from app.models.moderation import ModerationPolicy


router = APIRouter(
    prefix="/policies",
    tags=["Moderation Policies"],
)

DEVELOPMENT_TENANT_ID = uuid.UUID(
    "00000000-0000-0000-0000-000000000001"
)


def get_or_create_policy(db: Session) -> ModerationPolicyRecord:
    policy_record = db.query(ModerationPolicyRecord).filter_by(
        tenant_id=DEVELOPMENT_TENANT_ID
    ).first()

    if policy_record is None:
        default_policy = ModerationPolicy()

        policy_record = ModerationPolicyRecord(
            tenant_id=DEVELOPMENT_TENANT_ID,
            flag_threshold=default_policy.flag_threshold,
            reject_threshold=default_policy.reject_threshold,
            enabled_categories=default_policy.enabled_categories,
        )

        db.add(policy_record)
        db.commit()
        db.refresh(policy_record)

    return policy_record


def serialize_policy(record: ModerationPolicyRecord) -> dict:
    return ModerationPolicy(
        flag_threshold=record.flag_threshold,
        reject_threshold=record.reject_threshold,
        enabled_categories=record.enabled_categories,
    ).model_dump()


@router.get("/")
def get_policy(db: Session = Depends(get_db)):
    policy_record = get_or_create_policy(db)

    return {
        "message": "Current moderation policy",
        "policy": serialize_policy(policy_record),
    }


@router.put("/")
def update_policy(
    policy: ModerationPolicy,
    db: Session = Depends(get_db),
):
    try:
        policy_record = get_or_create_policy(db)

        policy_record.flag_threshold = policy.flag_threshold
        policy_record.reject_threshold = policy.reject_threshold
        policy_record.enabled_categories = policy.enabled_categories

        db.commit()
        db.refresh(policy_record)

        return {
            "message": "Moderation policy updated successfully",
            "policy": serialize_policy(policy_record),
        }

    except Exception:
        db.rollback()
        raise
