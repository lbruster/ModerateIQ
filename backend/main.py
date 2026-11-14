from fastapi import FastAPI

app = FastAPI(
    title="ModerateIQ API",
    description="AI-powered content moderation platform",
    version="0.1.0"
)


@app.get("/")
async def root():
    return {
        "message": "ModerateIQ API is running",
        "status": "ok"
    }