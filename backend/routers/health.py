# backend/routers/health.py
from fastapi import APIRouter, HTTPException
from services.ndvi import ndvi_service

router = APIRouter()

# Mock historical time-series data to feed the React Leaflet trend chart (Page 14)
MOCK_TIMESERIES = [
    {"date": "2026-05-10", "ndvi_mean": 0.6200, "health_score": 68},
    {"date": "2026-05-15", "ndvi_mean": 0.6800, "health_score": 73},
    {"date": "2026-05-20", "ndvi_mean": 0.7400, "health_score": 78},
    {"date": "2026-05-25", "ndvi_mean": 0.7900, "health_score": 82},
    {"date": "2026-05-30", "ndvi_mean": 0.8144, "health_score": 85}
]

@router.get("/{field_id}/latest")
async def get_latest_health(field_id: str):
    """Latest NDVI + health score (Section 10 Reference)"""
    return {
        "field_id": field_id,
        "ndvi_mean": 0.8144,
        "health_score": 85,
        "category": "lush",
        "pixel_count": 1250
    }

@router.get("/{field_id}/timeseries")
async def get_health_timeseries(field_id: str, days: int = 90):
    """90-day NDVI history for charting (Section 10 Reference)"""
    return MOCK_TIMESERIES

@router.get("/portfolio-stats")
async def get_portfolio_stats():
    """Portfolio summary statistics for front-end stats bar (Page 12/13)"""
    return {
        "total_fields": 12,
        "healthy_count": 8,
        "at_risk_count": 3,
        "critical_count": 1
    }

@router.post("/{field_id}/analyze")
async def trigger_satellite_analysis(field_id: str):
    """Trigger new satellite analysis engine (Section 10 Reference)"""
    return {
        "status": "processing",
        "message": f"Satellite calculation task queued for field {field_id}",
        "timestamp": "2026-05-31T12:11:00"
    }