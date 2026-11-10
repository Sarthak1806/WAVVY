from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.crud import crud_tool
from app.schemas.tool import ToolCreate, ToolResponse

router = APIRouter()

@router.get("/", response_model=List[ToolResponse])
def list_tools(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_tool.get_tools(db, skip=skip, limit=limit)

@router.post("/", response_model=ToolResponse)
def create_tool(tool: ToolCreate, db: Session = Depends(get_db)):
    return crud_tool.create_tool(db, tool)

@router.get("/{tool_id}", response_model=ToolResponse)
def get_tool(tool_id: int, db: Session = Depends(get_db)):
    db_tool = crud_tool.get_tool(db, tool_id=tool_id)
    if not db_tool:
        raise HTTPException(status_code=404, detail="Tool not found")
    return db_tool
