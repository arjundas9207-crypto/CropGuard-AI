# backend/routers/yield_prediction.py
from fastapi import APIRouter, HTTPException
from services.yield_predictor import yield_predictor

router = APIRouter()

# Mock historical forecasts to safely feed the front-end dashboard (Page 14/20)
MOCK_YIELD_HISTORY = [
    {
        "predicted_at": "2026-05-15T10:00:00",
        "harvest_date": "2026-09-15",
        "yield_mean": 4.150,
        "yield_lower": 3.740,
        "yield_upper": 4.560,
        "model_version": "v1.0.0"
    },
    {
        "predicted_at": "2026-05-30T14:30:00",
        "harvest_date": "2026-09-15",
        "yield_mean": 4.320,
        "yield_lower": 3.910,
        "yield_upper": 4.730,
        "model_version": "v1.0.0"
    }
]

@router.get("/{field_id}/prediction")
async def get_latest_prediction(field_id: str):
    """Latest yield forecast with 90% CI bounds (Section 10 & 8.2 Reference)"""
    return {
        "field_id": field_id,
        "predicted_at": "2026-05-31T12:15:00",
        "harvest_date": "2026-09-15",
        "yield_mean": 4.320,       # Expected tonnes per hectare
        "yield_lower": 3.910,      # 90% CI lower bound
        "yield_upper": 4.730,      # 90% CI upper bound
        "model_version": "v1.0.0",
        "r2_score": 0.8900
    }

@router.get("/{field_id}/history")
async def get_yield_history(field_id: str):
    """Historical yield predictions timeline (Section 10 Reference)"""
    return MOCK_YIELD_HISTORY