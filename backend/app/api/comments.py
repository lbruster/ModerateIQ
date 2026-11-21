
from fastapi import APIRouter, status

from app.models.comment import CommentCreate
from app.services.moderation import moderation_service


router = APIRouter(
    prefix="/comments",
    tags=["Comments"]
)


@router.post("/", status_code=status.HTTP_201_CREATED)
async def receive_comment(comment: CommentCreate):

    moderation_result = moderation_service.analyze(
        comment.content
    )

    return {
        "status": "processed",
        "message": "Comment successfully analyzed by ModerateIQ",
        "data": {
            "comment": comment.model_dump(),
            "moderation": moderation_result.model_dump()
        }
    }
