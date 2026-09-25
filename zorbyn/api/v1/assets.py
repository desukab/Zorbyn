from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from shapely.geometry import shape

from zorbyn.assets.passport import AssetPassport
from zorbyn.store import store

router = APIRouter(prefix="/assets", tags=["assets"])


class AssetCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    asset_type: str = "area"
    geometry: dict


class AssetResponse(BaseModel):
    asset_id: str
    name: str
    asset_type: str
    geometry: dict
    created_at: datetime
    observations: int
    events: int
    evidence: int


@router.post("", response_model=AssetResponse, status_code=201)
def create_asset(payload: AssetCreate) -> AssetResponse:
    try:
        geom = shape(payload.geometry)
    except Exception as exc:
        raise HTTPException(status_code=422, detail="invalid GeoJSON geometry") from exc
    if geom.is_empty or not geom.is_valid:
        raise HTTPException(status_code=422, detail="geometry must be non-empty and valid")
    passport = AssetPassport(
        asset_id=str(uuid4()),
        name=payload.name,
        asset_type=payload.asset_type,
        geometry=payload.geometry,
        created_at=datetime.now(timezone.utc),
    )
    store.put_asset(passport)
    return _response(passport)


@router.get("", response_model=list[AssetResponse])
def list_assets() -> list[AssetResponse]:
    return [_response(asset) for asset in store.list_assets()]


@router.get("/{asset_id}", response_model=AssetResponse)
def get_asset(asset_id: str) -> AssetResponse:
    passport = store.get_asset(asset_id)
    if passport is None:
        raise HTTPException(status_code=404, detail="asset not found")
    return _response(passport)


def _response(passport: AssetPassport) -> AssetResponse:
    return AssetResponse(
        asset_id=passport.asset_id,
        name=passport.name,
        asset_type=passport.asset_type,
        geometry=passport.geometry,
        created_at=passport.created_at,
        observations=len(passport.observations),
        events=len(passport.events),
        evidence=len(passport.evidence),
    )
