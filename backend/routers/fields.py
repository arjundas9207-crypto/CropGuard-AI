# backend/routers/fields.py
from fastapi import APIRouter, HTTPException

router = APIRouter()

# Temporary in-memory storage to match Section 5.3 database fields
MOCK_FIELDS = [
    {
        "id": "99999999-8888-7777-6666-555555555555",
        "name": "North Crop Sector",
        "owner_name": "Sammas",
        "crop_type": "rice",
        "area_hectares": 12.5,
        "geometry": {
            "type": "Polygon",
            "coordinates": [[[75.8, 11.4], [75.9, 11.4], [75.9, 11.5], [75.8, 11.5], [75.8, 11.4]]]
        },
        "planting_date": "2026-05-01T00:00:00",
        "soil_type": "alluvial",
        "irrigation": "drip",
        "risk_level": "low",
        "health_score": 85
    }
]

@router.get("/")
async def list_fields():
    """List all registered fields (Section 10 Reference)"""
    return MOCK_FIELDS

@router.post("/")
async def register_field(field_data: dict):
    """Register a new field with polygon (Section 10 Reference)"""
    import uuid
    new_id = str(uuid.uuid4())
    new_field = {
        "id": new_id,
        "name": field_data.get("name", "Unnamed Field"),
        "owner_name": field_data.get("owner_name", "Unknown"),
        "crop_type": field_data.get("crop_type", "wheat"),
        "area_hectares": field_data.get("area_hectares", 0.0),
        "geometry": field_data.get("geometry", {"type": "Polygon", "coordinates": []}),
        "planting_date": field_data.get("planting_date"),
        "soil_type": field_data.get("soil_type"),
        "irrigation": field_data.get("irrigation", "rainfed"),
        "risk_level": "low",
        "health_score": 100
    }
    MOCK_FIELDS.append(new_field)
    return new_field

@router.get("/{id}")
async def get_field_details(id: str):
    """Get field details + current status (Section 10 Reference)"""
    for field in MOCK_FIELDS:
        if field["id"] == id:
            return field
    raise HTTPException(status_code=404, detail="Field not found")

@router.put("/{id}")
async def update_field(id: str, update_data: dict):
    """Update field metadata (Section 10 Reference)"""
    for field in MOCK_FIELDS:
        if field["id"] == id:
            field.update(update_data)
            return field
    raise HTTPException(status_code=404, detail="Field not found")

@router.delete("/{id}")
async def remove_field(id: str):
    """Remove a field (Section 10 Reference)"""
    for index, field in enumerate(MOCK_FIELDS):
        if field["id"] == id:
            MOCK_FIELDS.pop(index)
            return {"status": "success", "message": f"Field {id} successfully removed"}
    raise HTTPException(status_code=404, detail="Field not found")