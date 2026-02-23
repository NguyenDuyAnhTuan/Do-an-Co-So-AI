"""
FastAPI Application Entry Point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import SQLAlchemyError

from app.core.config import settings
from app.api.v1 import auth, chat, slides, documents, users
from app.middleware.rate_limit import RateLimitMiddleware
from app.core.exceptions import (
    APIException,
    api_exception_handler,
    validation_exception_handler,
    sqlalchemy_exception_handler,
    general_exception_handler
)
from app.schemas.base import HealthResponse

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.API_VERSION,
    debug=settings.DEBUG,
    description="AI-powered Economics Slide Generator & Chatbot",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rate Limiting Middleware
app.add_middleware(
    RateLimitMiddleware,
    calls=settings.RATE_LIMIT_PER_MINUTE,
    period=60
)

# Exception Handlers
app.add_exception_handler(APIException, api_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(SQLAlchemyError, sqlalchemy_exception_handler)
app.add_exception_handler(Exception, general_exception_handler)

# Include routers
app.include_router(auth.router, prefix=f"/api/{settings.API_VERSION}/auth", tags=["Authentication"])
app.include_router(chat.router, prefix=f"/api/{settings.API_VERSION}/chat", tags=["Chat"])
app.include_router(slides.router, prefix=f"/api/{settings.API_VERSION}/slides", tags=["Slides"])
app.include_router(documents.router, prefix=f"/api/{settings.API_VERSION}/documents", tags=["Documents"])
app.include_router(users.router, prefix=f"/api/{settings.API_VERSION}/users", tags=["Users"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "AI Slide Chatbot API",
        "version": settings.API_VERSION,
        "docs": "/docs",
        "health": "/health"
    }

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint with detailed status"""
    return HealthResponse(
        status="healthy",
        version=settings.API_VERSION
    )

@app.on_event("startup")
async def startup_event():
    """Run on application startup"""
    print(f"🚀 Starting {settings.APP_NAME} v{settings.API_VERSION}")
    print(f"📝 Docs available at: /docs")
    print(f"🔐 Environment: {settings.APP_ENV}")

@app.on_event("shutdown")
async def shutdown_event():
    """Run on application shutdown"""
    print(f"👋 Shutting down {settings.APP_NAME}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
