from pydantic import BaseModel, HttpUrl

class ToolBase(BaseModel):
    name: str
    slug: str
    description: str
    website_url: HttpUrl
    pricing_model: str
    category_id: int

class ToolCreate(ToolBase):
    pass

class ToolResponse(ToolBase):
    id: int

    class Config:
        from_attributes = True
