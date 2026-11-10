from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.engine.recommender import recommender
from app.schemas.recommendation import RecommendationQuery
from app.schemas.tool import ToolResponse

router = APIRouter()

@router.post("/", response_model=List[ToolResponse])
def get_recommendations(query: RecommendationQuery, db: Session = Depends(get_db)):
    return recommender.recommend(db, query)
