from sqlalchemy.orm import Session
from backend.app import models, schemas
from datetime import datetime, timedelta
from sqlalchemy import and_

def get_task(db: Session, task_id: int):
    return db.query(models.Task).filter(models.Task.id == task_id).first()

def get_tasks(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Task).offset(skip).limit(limit).all()

def create_task(db: Session, task: schemas.TaskCreate):
    db_task = models.Task(
        name=task.name,
        description=task.description,
        deal_id=task.deal_id,
        worker_id=task.worker_id,
        planned_date=task.planned_date
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def update_task(db: Session, task_id: int, task: schemas.TaskUpdate):
    db_task = get_task(db, task_id=task_id)
    if db_task:
        update_data = task.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_task, field, value)
        db_task.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(db_task)
    return db_task

def delete_task(db: Session, task_id: int):
    db_task = get_task(db, task_id=task_id)
    if db_task:
        db.delete(db_task)
        db.commit()
    return db_task

def start_task(db: Session, task_id: int):
    db_task = get_task(db, task_id=task_id)
    if db_task:
        db_task.start_time = datetime.utcnow()
        db_task.is_completed = False
        db.commit()
        db.refresh(db_task)
    return db_task

def end_task(db: Session, task_id: int):
    db_task = get_task(db, task_id=task_id)
    if db_task and db_task.start_time:
        db_task.end_time = datetime.utcnow()
        db_task.duration = db_task.end_time - db_task.start_time
        db_task.is_completed = True
        db.commit()
        db.refresh(db_task)
    return db_task

def approve_task(db: Session, task_id: int):
    db_task = get_task(db, task_id=task_id)
    if db_task and db_task.is_completed:
        db_task.is_approved = True
        db.commit()
        db.refresh(db_task)
    return db_task
