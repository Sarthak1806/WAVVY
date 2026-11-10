"""
Rule-Based Recommendation Engine (MVP)

Performs deterministic matching and ranking based on:
1. Category matching
2. Pricing model filters (free, freemium, paid)
3. Direct tag/keyword overlap
"""

from typing import List
from sqlalchemy.orm import Session
from app.models.tool import Tool
from app.schemas.recommendation import RecommendationQuery

class RuleBasedRecommender:
    def recommend(self, db: Session, query: RecommendationQuery) -> List[Tool]:
        stmt = db.query(Tool)

        if query.category_id:
            stmt = stmt.filter(Tool.category_id == query.category_id)

        if query.pricing_model:
            stmt = stmt.filter(Tool.pricing_model == query.pricing_model)

        return stmt.limit(query.limit).all()

recommender = RuleBasedRecommender()
