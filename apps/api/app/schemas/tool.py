from datetime import datetime
from typing import List, Literal, Optional
from pydantic import BaseModel, ConfigDict, Field, HttpUrl
from app.schemas.category import CategoryResponse
from app.schemas.tag import TagResponse

PricingModel = Literal["free", "freemium", "paid", "open_source", "contact_for_pricing"]


class ToolBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=150)
    slug: str = Field(..., min_length=1, max_length=150)
    description: str = Field(..., min_length=1)
    website_url: HttpUrl
    pricing_model: PricingModel = "freemium"
    rating: float = Field(default=0.0, ge=0.0, le=5.0)
    popularity_score: int = Field(default=0, ge=0)
    is_featured: bool = False
    category_id: int


class ToolCreate(ToolBase):
    tags: List[str] = Field(default_factory=list)


class ToolResponse(ToolBase):
    id: int
    created_at: datetime
    category: Optional[CategoryResponse] = None
    tags: List[TagResponse] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True)
