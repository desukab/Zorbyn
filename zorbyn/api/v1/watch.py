from __future__ import annotations

from fastapi import APIRouter, HTTPException

from zorbyn.store import store

router = APIRouter(prefix="/watch", tags=["watch"])


@router.get("/{asset_id}")
def watch_asset(asset_id: str) -> dict:
    passport = store.get_asset(asset_id)
    if passport is None:
        raise HTTPException(status_code=404, detail="asset not found")
    return {
        "asset_id": asset_id,
        "status": "awaiting_observations",
        "observations": passport.observations,
        "events": passport.events,
        "evidence": passport.evidence,
    }
