from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.crud import crud_category, crud_tool
from app.schemas.tool import PricingModel, ToolCreate, ToolResponse

router = APIRouter()


@router.get("/", response_model=List[ToolResponse])
def list_tools(
    q: Optional[str] = Query(default=None, description="Keyword search"),
    category_id: Optional[int] = None,
    category_slug: Optional[str] = None,
    pricing_model: Optional[PricingModel] = None,
    tag: Optional[str] = None,
    skip: int = 0,
    limit: int = Query(default=50, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return crud_tool.get_tools(
        db,
        skip=skip,
        limit=limit,
        q=q,
        category_id=category_id,
        category_slug=category_slug,
        pricing_model=pricing_model,
        tag=tag,
    )


@router.post("/", response_model=ToolResponse, status_code=status.HTTP_201_CREATED)
def create_tool(tool: ToolCreate, db: Session = Depends(get_db)):
    if not crud_category.get_category(db, category_id=tool.category_id):
        raise HTTPException(status_code=404, detail="Category not found")
    if crud_tool.get_tool_by_slug(db, slug=tool.slug):
        raise HTTPException(status_code=409, detail="Tool slug already exists")
    return crud_tool.create_tool(db, tool)


@router.get("/{tool_id}", response_model=ToolResponse)
def get_tool(tool_id: int, db: Session = Depends(get_db)):
    db_tool = crud_tool.get_tool(db, tool_id=tool_id)
    if not db_tool:
        raise HTTPException(status_code=404, detail="Tool not found")
    return db_tool
