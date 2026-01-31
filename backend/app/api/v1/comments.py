from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List

from backend.app import schemas, models
from backend.app.database import get_db
from backend.app.services import comment_service
from backend.app.utils import file_upload

router = APIRouter()

@router.post("/", response_model=schemas.Comment)
def create_comment(comment: schemas.CommentCreate, db: Session = Depends(get_db)):
    return comment_service.create_comment(db=db, comment=comment)

@router.get("/", response_model=List[schemas.Comment])
def read_comments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    comments = comment_service.get_comments(db, skip=skip, limit=limit)
    return comments

@router.get("/{comment_id}", response_model=schemas.Comment)
def read_comment(comment_id: int, db: Session = Depends(get_db)):
    db_comment = comment_service.get_comment(db, comment_id=comment_id)
    if db_comment is None:
        raise HTTPException(status_code=404, detail="Comment not found")
    return db_comment

@router.put("/{comment_id}", response_model=schemas.Comment)
def update_comment(comment_id: int, comment: schemas.CommentUpdate, db: Session = Depends(get_db)):
    db_comment = comment_service.get_comment(db, comment_id=comment_id)
    if db_comment is None:
        raise HTTPException(status_code=404, detail="Comment not found")
    return comment_service.update_comment(db=db, comment_id=comment_id, comment=comment)

@router.delete("/{comment_id}", response_model=schemas.Comment)
def delete_comment(comment_id: int, db: Session = Depends(get_db)):
    db_comment = comment_service.get_comment(db, comment_id=comment_id)
    if db_comment is None:
        raise HTTPException(status_code=404, detail="Comment not found")
    return comment_service.delete_comment(db=db, comment_id=comment_id)

@router.post("/upload_photo")
async def upload_photo(file: UploadFile = File(...)):
    photo_url = await file_upload.upload_file(file)
    return {"photo_url": photo_url}
