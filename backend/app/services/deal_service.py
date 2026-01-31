from sqlalchemy.orm import Session
from backend.app import models, schemas
from datetime import datetime

def get_deal(db: Session, deal_id: int):
    return db.query(models.Deal).filter(models.Deal.id == deal_id).first()

def get_deals(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Deal).offset(skip).limit(limit).all()

def create_deal(db: Session, deal: schemas.DealCreate):
    db_deal = models.Deal(
        name=deal.name,
        description=deal.description,
        manager_id=deal.manager_id
    )
    db.add(db_deal)
    db.commit()
    db.refresh(db_deal)
    return db_deal

def update_deal(db: Session, deal_id: int, deal: schemas.DealUpdate):
    db_deal = get_deal(db, deal_id=deal_id)
    if db_deal:
        update_data = deal.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_deal, field, value)
        db_deal.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(db_deal)
    return db_deal

def delete_deal(db: Session, deal_id: int):
    db_deal = get_deal(db, deal_id=deal_id)
    if db_deal:
        db.delete(db_deal)
        db.commit()
    return db_deal
