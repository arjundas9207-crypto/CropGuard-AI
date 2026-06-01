# backend/routers/alerts.py
from fastapi import APIRouter, HTTPException

router = APIRouter()

# Temporary placeholder storage for alerts tracking based on PDF schema
MOCK_ALERTS = [
    {
        "id": "11111111-2222-3333-4444-555555555555",
        "field_id": "FLD-KRL-001",
        "damage_type": "drought_stress",
        "confidence": 0.85,
        "severity": "high",
        "is_read": False
    },
    {
        "id": "22222222-3333-4444-5555-666666666666",
        "field_id": "FLD-KRL-002",
        "damage_type": "flood_damage",
        "confidence": 0.92,
        "severity": "critical",
        "is_read": True
    }
]

@router.get("/")
async def list_alerts(limit: int = 10):
    """
    List alerts (paginated) as requested in API reference Section 10
    """
    return MOCK_ALERTS[:limit]

@router.put("/{id}/read")
async def mark_alert_as_read(id: str):
    """
    Mark alert as read as requested in API reference Section 10
    """
    for alert in MOCK_ALERTS:
        if alert["id"] == id:
            alert["is_read"] = True
            return {"status": "success", "message": f"Alert {id} marked as read"}
    raise HTTPException(status_code=404, detail="Alert not found")
