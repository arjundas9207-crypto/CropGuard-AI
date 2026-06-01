# backend/routers/__init__.py
from .fields import router as fields_router
from .health import router as health_router
from .yield_prediction import router as yield_router
from .alerts import router as alerts_router