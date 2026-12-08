from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.models.tag import Tag
from app.schemas.tag import TagResponse

router = APIRouter()


@router.get("/", response_model=List[TagResponse])
def list_tags(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(Tag).order_by(Tag.name.asc()).offset(skip).limit(limit).all()
