
from fastapi import APIRouter, status

from app.models.comment import CommentCreate


router = APIRouter(
    prefix="/comments",
    tags=["Comments"]
)


@router.post("/", status_code=status.HTTP_201_CREATED)
async def receive_comment(comment: CommentCreate):
    return {
        "status": "received",
        "message": "Comment successfully received by ModerateIQ",
        "data": comment.model_dump()
    }
