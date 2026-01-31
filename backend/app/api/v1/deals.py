from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from backend.app import schemas, models
from backend.app.database import get_db
from backend.app.services import deal_service

router = APIRouter()

@router.post("/", response_model=schemas.Deal)
def create_deal(deal: schemas.DealCreate, db: Session = Depends(get_db)):
    return deal_service.create_deal(db=db, deal=deal)

@router.get("/", response_model=List[schemas.Deal])
def read_deals(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    deals = deal_service.get_deals(db, skip=skip, limit=limit)
    return deals

@router.get("/{deal_id}", response_model=schemas.DealWithRelations)
def read_deal(deal_id: int, db: Session = Depends(get_db)):
    db_deal = deal_service.get_deal(db, deal_id=deal_id)
    if db_deal is None:
        raise HTTPException(status_code=404, detail="Deal not found")
    return db_deal

@router.put("/{deal_id}", response_model=schemas.Deal)
def update_deal(deal_id: int, deal: schemas.DealUpdate, db: Session = Depends(get_db)):
    db_deal = deal_service.get_deal(db, deal_id=deal_id)
    if db_deal is None:
        raise HTTPException(status_code=404, detail="Deal not found")
    return deal_service.update_deal(db=db, deal_id=deal_id, deal=deal)

@router.delete("/{deal_id}", response_model=schemas.Deal)
def delete_deal(deal_id: int, db: Session = Depends(get_db)):
    db_deal = deal_service.get_deal(db, deal_id=deal_id)
    if db_deal is None:
        raise HTTPException(status_code=404, detail="Deal not found")
    return deal_service.delete_deal(db=db, deal_id=deal_id)
