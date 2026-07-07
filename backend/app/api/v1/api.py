from fastapi import APIRouter
from app.api.v1.base import router as base_router

api_router = APIRouter()
api_router.include_router(base_router, tags=["base"])
# Other routers like /doctors, /patients will be included here later
