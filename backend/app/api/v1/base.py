from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.dependencies.db import get_db_session
from app.core.config import settings
from datetime import datetime, timezone

router = APIRouter()

@router.get("/")
async def root():
    return {"message": f"Welcome to {settings.PROJECT_NAME} API"}

@router.get("/health")
async def health_check(db: AsyncSession = Depends(get_db_session)):
    db_status = "ok"
    try:
        await db.execute(text("SELECT 1"))
    except Exception as e:
        db_status = f"failed: {str(e)}"

    return {
        "status": "healthy" if db_status == "ok" else "unhealthy",
        "database_connection": db_status,
        "api_version": settings.API_VERSION,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

@router.get("/version")
async def get_version():
    return {"version": settings.API_VERSION}
