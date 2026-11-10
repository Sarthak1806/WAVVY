from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.tool import Tool
from app.schemas.tool import ToolCreate

def get_tool(db: Session, tool_id: int) -> Optional[Tool]:
    return db.query(Tool).filter(Tool.id == tool_id).first()

def get_tools(db: Session, skip: int = 0, limit: int = 100) -> List[Tool]:
    return db.query(Tool).offset(skip).limit(limit).all()

def create_tool(db: Session, tool: ToolCreate) -> Tool:
    db_tool = Tool(**tool.model_dump())
    db.add(db_tool)
    db.commit()
    db.refresh(db_tool)
    return db_tool
