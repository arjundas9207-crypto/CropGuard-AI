#backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from database import create_tables
from routers import fields_router, health_router, yield_router, alerts_router
import logging

# Fixed capital L in getLogger
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: create DB tables dynamically
    try:
        await create_tables()
    except Exception as e:
        logger.error(f"Database table creation skipped or failed: {e}")
        
    logger.info("CropGuard AI API started successfully")
    yield
    logger.info("Shutting down CropGuard AI API")

app = FastAPI(
    title="CropGuard AI API",
    description="Crop monitoring and damage assessment platform",
    version="1.0.0",
    lifespan=lifespan
)

# CORS configuration for React frontend dashboard mapping
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://cropguard.yourdomain.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers cleanly using our initialized aliases
app.include_router(fields_router, prefix="/api/v1/fields", tags=["Fields"])
app.include_router(health_router, prefix="/api/v1/health", tags=["Crop Health"])
app.include_router(yield_router, prefix="/api/v1/yield", tags=["Yield"])
app.include_router(alerts_router, prefix="/api/v1/alerts", tags=["Alerts"])

@app.get("/health")
async def health_check():
    # Fixed the 4-space indentation for the return statement
    return {"status": "healthy", "service": "CropGuard AI API"}