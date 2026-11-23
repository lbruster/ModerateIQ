
from fastapi import APIRouter

from app.models.moderation import ModerationPolicy
from app.services.moderation import moderation_service


router = APIRouter(
    prefix="/policies",
    tags=["Moderation Policies"]
)


@router.get("/")
async def get_policy():
    return {
        "message": "Current moderation policy",
        "policy": moderation_service.policy.model_dump()
    }


@router.put("/")
async def update_policy(policy: ModerationPolicy):

    moderation_service.update_policy(policy)

    return {
        "message": "Moderation policy updated successfully",
        "policy": moderation_service.policy.model_dump()
    }
