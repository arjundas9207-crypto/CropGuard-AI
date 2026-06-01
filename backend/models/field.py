#backend/models/field.py

from sqlalchemy import Column, String, Float, DateTime, JSON, Enum

from sqlalchemy.dialects.postgresql import UUID

from geoalchemy2 import Geometry

from database import Base

import uuid, enum

from datetime import datetime

class RiskLevel (enum.Enum):

LOW = "low"

MEDIUM = "medium"

HIGH = "high"

CRITICAL = "critical"

class Field(Base):

    __tablename__ = "fields"

    id = Column (UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(200), nullable=False)

    owner_name = Column(String(200))

    crop_type = Column(String(100), nullable=False) # wheat, maize, rice, etc.
    area_hectares = Column (Float, nullable=False)

    geometry = Column (Geometry("POLYGON", srid=4326)) # PostGIS polygon

    planting_date = Column(DateTime)

    harvest_date = Column(DateTime)

    soil_type = Column(String(100))

    irrigation = Column(String(50)) # rainfed, drip, flood, sprinkler

    risk_level = Column (Enum (RiskLevel), default=RiskLevel.LOW)

    loan_amount = Column (Float) # For lending risk calculations
    insured_value = Column(Float) # For insurance calculations
    metadata_json = Column(JSON, default={})

    created_at = Column(DateTime, default=datetime.utcnow)

    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)