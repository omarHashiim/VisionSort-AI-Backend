
from fastapi import FastAPI

from backend.app.routes.prediction import router as prediction_router

# Database imports
from backend.database import engine, Base
from backend import models

# Create FastAPI application
app = FastAPI(
    title="VisionSort AI",
    description="AI-powered Object Detection System",
    version="1.0.0"
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Register API routes
app.include_router(prediction_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to VisionSort AI Backend!",
        "status": "Running"
    }
