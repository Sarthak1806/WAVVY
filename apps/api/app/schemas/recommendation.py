from typing import List, Optional
from pydantic import BaseModel
from app.schemas.tool import ToolResponse

class RecommendationQuery(BaseModel):
    category_id: Optional[int] = None
    pricing_model: Optional[str] = None
    tags: Optional[List[str]] = None
    limit: int = 10

class RecommendationResponse(BaseModel):
    tools: List[ToolResponse]
    reasoning: Optional[str] = None
