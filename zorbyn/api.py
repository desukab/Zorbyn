from fastapi import FastAPI
from zorbyn.config import settings

app = FastAPI(title="Zorbyn API", version="0.1.0")

@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "zorbyn", "environment": settings.environment}

@app.get("/api/v1/area/hyderabad")
def hyderabad_area() -> dict:
    return {"name": "Hyderabad", "bbox": [settings.hyderabad_min_lon, settings.hyderabad_min_lat, settings.hyderabad_max_lon, settings.hyderabad_max_lat], "status": "configured"}
