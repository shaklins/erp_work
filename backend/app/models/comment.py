from sqlalchemy import Column, Integer, Text, DateTime, ForeignKey, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from backend.app.database import Base

class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text)
    author_id = Column(Integer, ForeignKey("users.id"))
    deal_id = Column(Integer, ForeignKey("deals.id"), nullable=True)
    task_id = Column(Integer, ForeignKey("tasks.id"), nullable=True)
    photo_url = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    author = relationship("User")
    deal = relationship("Deal")
    task = relationship("Task")

    def __repr__(self):
        return f"<Comment {self.id}>"
