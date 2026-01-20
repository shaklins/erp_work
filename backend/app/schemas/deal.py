from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
from .task import Task
from .comment import Comment

class DealBase(BaseModel):
    name: str
    description: Optional[str] = None

class DealCreate(DealBase):
    manager_id: int

class DealUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None

class DealInDBBase(DealBase):
    id: int
    manager_id: int
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class Deal(DealInDBBase):
    pass

class DealWithRelations(DealInDBBase):
    tasks: List[Task] = []
    comments: List[Comment] = []
