from typing import List, Optional
from pydantic import BaseModel, Field
from app.schemas.tool import PricingModel, ToolResponse


class RecommendationQuery(BaseModel):
    query: Optional[str] = Field(default=None, description="Use-case or keyword query")
    category_id: Optional[int] = None
    category_slug: Optional[str] = None
    pricing_model: Optional[PricingModel] = None
    tags: Optional[List[str]] = None
    limit: int = Field(default=10, ge=1, le=50)


class RecommendedTool(BaseModel):
    tool: ToolResponse
    score: float
    reasons: List[str] = Field(default_factory=list)


class RecommendationResponse(BaseModel):
    results: List[RecommendedTool]
    total: int
    applied_rules: List[str] = Field(default_factory=list)
