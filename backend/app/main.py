from fastapi import FastAPI
from .routes import chat
from .config import Config

# Validate configuration on startup
Config.validate()

app = FastAPI(
    title="Professional AI File Discovery Agent",
    description="A production-style AI assistant for Google Drive file discovery.",
    version="1.0.0"
)

# Include routers
app.include_router(chat.router, prefix="/api/v1", tags=["Chat"])

@app.get("/")
def read_root():
    return {
        "status": "online",
        "message": "Professional AI File Discovery Agent API is running",
        "docs": "/docs"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
