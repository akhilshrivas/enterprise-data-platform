from fastapi import APIRouter
from app.core.config import settings

router = APIRouter()

@router.get("/", tags=["System"])
async def root():
    """Root endpoint."""
    return {"message": "Welcome to the Enterprise Data Platform API"}

@router.get("/health", tags=["System"])
async def health_check():
    """Health check endpoint to verify service liveness."""
    return {"status": "healthy"}

@router.get("/version", tags=["System"])
async def get_version():
    """Returns the current API version."""
    return {"version": settings.APP_VERSION}
