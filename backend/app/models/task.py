from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Boolean, Time
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from backend.app.database import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(Text)
    deal_id = Column(Integer, ForeignKey("deals.id"))
    worker_id = Column(Integer, ForeignKey("users.id"))
    planned_date = Column(DateTime(timezone=True))
    start_time = Column(DateTime(timezone=True))
    end_time = Column(DateTime(timezone=True))
    duration = Column(Time)
    is_completed = Column(Boolean, default=False)
    is_approved = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    deal = relationship("Deal")
    worker = relationship("User", foreign_keys=[worker_id])
    approver = relationship("User", foreign_keys=[worker_id])  # Will be updated to manager
    comments = relationship("Comment", backref="task", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Task {self.name}>"
