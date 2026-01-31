from sqlalchemy.orm import Session
from backend.app import models, schemas
from datetime import datetime

def get_comment(db: Session, comment_id: int):
    return db.query(models.Comment).filter(models.Comment.id == comment_id).first()

def get_comments(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Comment).offset(skip).limit(limit).all()

def create_comment(db: Session, comment: schemas.CommentCreate):
    db_comment = models.Comment(
        content=comment.content,
        author_id=comment.author_id,
        deal_id=comment.deal_id,
        task_id=comment.task_id,
        photo_url=comment.photo_url
    )
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment

def update_comment(db: Session, comment_id: int, comment: schemas.CommentUpdate):
    db_comment = get_comment(db, comment_id=comment_id)
    if db_comment:
        update_data = comment.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_comment, field, value)
        db.commit()
        db.refresh(db_comment)
    return db_comment

def delete_comment(db: Session, comment_id: int):
    db_comment = get_comment(db, comment_id=comment_id)
    if db_comment:
        db.delete(db_comment)
        db.commit()
    return db_comment
