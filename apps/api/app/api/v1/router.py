from fastapi import APIRouter
from app.api.v1.endpoints import categories, health, recommend, tags, tools

api_v1_router = APIRouter()

api_v1_router.include_router(health.router, prefix="/health", tags=["Health"])
api_v1_router.include_router(tools.router, prefix="/tools", tags=["Tools"])
api_v1_router.include_router(categories.router, prefix="/categories", tags=["Categories"])
api_v1_router.include_router(tags.router, prefix="/tags", tags=["Tags"])
api_v1_router.include_router(recommend.router, prefix="/recommend", tags=["Recommendations"])
