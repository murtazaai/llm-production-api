from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from slowapi.errors import RateLimitExceeded
import logging
import time
from .config import get_settings
from .routes import router
from .middleware import (
    AuthMiddleware, 
    LoggingMiddleware, 
    rate_limit_exceeded_handler,
    limiter
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

settings = get_settings()

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="""
    Production-ready LLM API with OpenAI integration.
    
    ## Features
    * 🔐 API Key Authentication
    * ⚡ Rate Limiting
    * 📝 Request/Response Logging
    * 🛡️ Error Handling
    * 📊 Health Checks
    * 🚀 Async Processing
    
    ## Authentication
    Include your API key in the `X-API-Key` header for all requests.
    """,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add rate limiter state
app.state.limiter = limiter

# Exception handler for rate limiting
app.add_exception_handler(RateLimitExceeded, rate_limit_exceeded_handler)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Custom middleware
app.add_middleware(LoggingMiddleware)
app.add_middleware(AuthMiddleware)

# Include routes
app.include_router(router, prefix=settings.API_PREFIX, tags=["LLM Operations"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "LLM Production API",
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "health": f"{settings.API_PREFIX}/health"
    }

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler"""
    logging.error(f"Unhandled exception: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "detail": str(exc),
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)