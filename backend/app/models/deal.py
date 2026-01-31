from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from backedn.app.database import Base

class Deal(Base):
    __tablename__ = "deals"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(Text)
    manager_id = Column(Integer, ForeignKey("users.id"))
    status = Column(String, default="active")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    manager = relationship("User", backref="managed_deals")
    tasks = relationship("Task", backref="deal", cascade="all, delete-orphan")
    comments = relationship("Comment", backref="deal", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Deal {self.name}>"
