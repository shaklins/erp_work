from pydantic import BaseModel
from datetime import datetime, time
from typing import Optional, List
from .comment import Comment

class TaskBase(BaseModel):
    name: str
    description: Optional[str] = None
    planned_date: datetime

class TaskCreate(TaskBase):
    deal_id: int
    worker_id: int

class TaskUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    planned_date: Optional[datetime] = None
    is_completed: Optional[bool] = None
    is_approved: Optional[bool] = None

class TaskInDBBase(TaskBase):
    id: int
    deal_id: int
    worker_id: int
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    duration: Optional[time] = None
    is_completed: bool
    is_approved: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class Task(TaskInDBBase):
    pass

class TaskWithRelations(TaskInDBBase):
    comments: List[Comment] = []
