from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class CommentBase(BaseModel):
    content: str
    photo_url: Optional[str] = None

class CommentCreate(CommentBase):
    author_id: int
    deal_id: Optional[int] = None
    task_id: Optional[int] = None

class CommentUpdate(BaseModel):
    content: Optional[str] = None
    photo_url: Optional[str] = None

class CommentInDBBase(CommentBase):
    id: int
    author_id: int
    deal_id: Optional[int] = None
    task_id: Optional[int] = None
    created_at: datetime

    class Config:
        orm_mode = True

class Comment(CommentInDBBase):
    pass

class CommentInDB(CommentInDBBase):
    pass
