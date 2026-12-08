from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.engine.recommender import recommender
from app.schemas.recommendation import RecommendationQuery, RecommendationResponse

router = APIRouter()


@router.post("/", response_model=RecommendationResponse)
def get_recommendations(query: RecommendationQuery, db: Session = Depends(get_db)):
    return recommender.recommend(db, query)


@router.get("/similar/{tool_id}", response_model=RecommendationResponse)
def get_similar_tools(
    tool_id: int,
    limit: int = Query(default=5, ge=1, le=20),
    db: Session = Depends(get_db),
):
    response = recommender.recommend_similar(db, tool_id=tool_id, limit=limit)
    if response is None:
        raise HTTPException(status_code=404, detail="Tool not found")
    return response
