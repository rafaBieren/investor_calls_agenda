"""FastAPI Application"""
from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(
    title="Investor Calls Agenda API",
    description="API for managing investor calls agenda",
    version="1.0.0"
)


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return JSONResponse(
        status_code=200,
        content={
            "status": "healthy",
            "message": "Application is running"
        }
    )


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Investor Calls Agenda API",
        "health_check": "/health"
    }
