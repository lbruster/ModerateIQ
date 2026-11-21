
from fastapi import FastAPI

from app.core.config import settings


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="AI-powered content moderation platform",
    debug=settings.debug
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to ModerateIQ API",
        "status": "running",
        "version": settings.app_version
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "environment": settings.environment
    }
