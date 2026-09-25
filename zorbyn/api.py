from fastapi import FastAPI
from zorbyn.config import settings
from zorbyn.api.v1.assets import router as assets_router
from zorbyn.api.v1.watch import router as watch_router
from zorbyn.api.v1.health import router as health_router

app = FastAPI(title="Zorbyn API", version="0.2.0")
app.include_router(assets_router, prefix="/api/v1")
app.include_router(watch_router, prefix="/api/v1")
app.include_router(health_router, prefix="/api/v1")

@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "zorbyn", "environment": settings.environment}

@app.get("/api/v1/area/hyderabad")
def hyderabad_area() -> dict:
    return {"name": "Hyderabad", "bbox": [settings.hyderabad_min_lon, settings.hyderabad_min_lat, settings.hyderabad_max_lon, settings.hyderabad_max_lat], "status": "configured"}
