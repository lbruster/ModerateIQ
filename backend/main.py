
from fastapi import FastAPI
from app.api.comments import router as comments_router
from app.core.config import settings
from app.api.policies import router as policies_router

app = FastAPI(
    
    title=settings.app_name,
    version=settings.app_version,
    description="AI-powered content moderation platform",
    debug=settings.debug
)

app.include_router(comments_router)
app.include_router(policies_router)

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
