from fastapi import FastAPI

app = FastAPI(
    title="ModerateIQ Test API",
    version="0.1.0"
)


@app.get("/")
async def root():
    return {
        "message": "Hello from ModerateIQ!",
        "status": "success"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }