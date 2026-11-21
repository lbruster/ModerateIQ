
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class CommentCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    content: str = Field(
        ...,
        min_length=1,
        max_length=10000,
        description="The comment text to moderate"
    )

    author_name: Optional[str] = Field(
        default=None,
        max_length=200
    )

    source: str = Field(
        default="api",
        max_length=100
    )

    external_id: Optional[str] = Field(
        default=None,
        max_length=255
    )
